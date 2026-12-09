# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The language packs. Every folder here that holds a pack.py is one language of the calendar.

To add a language, copy an existing folder, give it a new name and change its files (docs/ADDING_A_LANGUAGE.md
explains each one). The app finds it at the next start; nothing else needs to change.

    available() -> [(id, name)] in picker order
    load(id)    -> Language, with the pack's settings and its modules (lunar, pages, theme, places)
"""
from __future__ import annotations

import importlib
import os
from dataclasses import dataclass
from functools import lru_cache
from types import ModuleType

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = "lower_tanana"


@dataclass(frozen=True)
class Language:
    id: str
    pack: ModuleType
    lunar: ModuleType
    pages: ModuleType
    theme: ModuleType
    places: ModuleType

    @property
    def name(self) -> str:
        return self.pack.NAME

    @property
    def title(self) -> str:
        return self.pack.TITLE


@lru_cache(maxsize=1)
def _found() -> tuple:
    out = []
    for d in sorted(os.listdir(HERE)):
        if d.startswith(("_", ".")) or not os.path.isfile(os.path.join(HERE, d, "pack.py")):
            continue
        pack = importlib.import_module(f"languages.{d}.pack")
        out.append((getattr(pack, "ORDER", 999), d, pack.NAME))
    return tuple(sorted(out))


def available() -> list[tuple[str, str]]:
    """(id, name) of every language pack, in picker order."""
    return [(d, name) for _o, d, name in _found()]


def ids() -> list[str]:
    return [d for d, _n in available()]


@lru_cache(maxsize=None)
def load(lang_id: str) -> Language:
    if lang_id not in ids():
        lang_id = DEFAULT if DEFAULT in ids() else ids()[0]
    mod = lambda m: importlib.import_module(f"languages.{lang_id}.{m}")  # noqa: E731
    return Language(id=lang_id, pack=mod("pack"), lunar=mod("lunar"), pages=mod("pages"), theme=mod("theme"),
                    places=mod("places"))
