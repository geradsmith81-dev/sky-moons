r"""Shared test set-up for Sky Moons.

Tests run offline: the proxy variables are cleared and sockets may only connect to this computer
(blocking DNS alone is not enough). No real credentials are used. Run from the SkyMoonsApp folder:
    .venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider
"""
from __future__ import annotations

import ipaddress
import os
import shutil
import socket
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (os.path.join(ROOT, "core"), ROOT):
    if _p not in sys.path:
        sys.path.insert(0, _p)

LANGS = ("lower_tanana", "middle_tanana", "tanacross", "upper_tanana", "koyukon")

PROXY_VARS = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy")
DESKTOP_VARS = ("SKYMOONS_DESKTOP", "SKYMOONS_SHARE_PASSWORD", "SKYMOONS_SHARING", "SKYMOONS_CLEAR_DIRS",
                "SKYMOONS_EPHEM_CACHE")


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    for v in PROXY_VARS:
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setenv("NO_PROXY", "*")
    real_connect = socket.socket.connect

    def guarded(self, address):
        host = address[0] if isinstance(address, tuple) else address
        try:
            ok = ipaddress.ip_address(str(host).split("%")[0]).is_loopback
        except ValueError:
            ok = host == "localhost"
        if not ok:
            raise OSError(f"test is offline: refused connection to {host!r}")
        return real_connect(self, address)

    monkeypatch.setattr(socket.socket, "connect", guarded)
    yield


@pytest.fixture
def hosted_env(monkeypatch):
    """No desktop environment variables: the app behaves as the hosted (GitHub / Community Cloud) copy."""
    for v in DESKTOP_VARS:
        monkeypatch.delenv(v, raising=False)
    monkeypatch.chdir(ROOT)
    yield


def run_app(session=None, timeout=300, lang=None):
    """Run app.py once in AppTest with the given session_state values (and language, if given)."""
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(os.path.join(ROOT, "app.py"), default_timeout=timeout)
    if lang:
        at.session_state["lang"] = lang
    for k, v in (session or {}).items():
        at.session_state[k] = v
    at.run()
    return at


@pytest.fixture
def work_dir(request):
    """A scratch folder under tests/_work (removed afterwards). Made with os.makedirs rather than pytest's
    tmp_path, whose owner-only folders some sandboxed test computers cannot open."""
    path = os.path.join(ROOT, "tests", "_work", request.node.name.replace("[", "_").replace("]", ""))
    shutil.rmtree(path, ignore_errors=True)
    os.makedirs(path)
    yield path
    shutil.rmtree(path, ignore_errors=True)
