# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Every feast, fast, season and saint the calendar can show has a pop-up note; the year wheel reaches the page."""
from __future__ import annotations

import base64
from datetime import date, timedelta

from languages.lower_tanana import church_notes as cn
import episcopal as ep
from languages.lower_tanana import popups as pp
from episcopal_data import CALENDAR


def test_every_calendar_name_has_a_note():
    missing = [n for _, _, n, _ in CALENDAR if not cn.note(n)]
    assert not missing, missing


def test_every_feast_season_and_devotion_shown_has_a_note():
    missing = set()
    d = date(2024, 1, 1)
    while d < date(2032, 1, 1):
        day = ep.day(d)
        for n, _ in day.feasts:
            if not cn.note(n):
                missing.add(n)
        if not cn.season(day.season)[1]:
            missing.add(day.season)
        if day.devotion and not cn.devotion(day.devotion):
            missing.add(day.devotion)
        d += timedelta(days=1)
    assert not missing, sorted(missing)


def test_popups_are_html_details():
    assert "<details" in pp.church_day("Ash Wednesday", "fast")
    assert "<details" in pp.season("Lent")
    assert "<details" in pp.church_day("Herman of Alaska, Missionary, 1837")


def test_wheel_is_an_image_holding_the_svg():
    from languages.lower_tanana import lunar as lunar
    from languages.lower_tanana import wheel as wheel
    blk = lunar.build(lunar.Rules(64.8378, -147.7164, "America/Anchorage"), 2026, 2026)
    tag = wheel.img_tag(blk.year(2026), date(2026, 12, 8), 0.1, False)
    assert tag.startswith("<img class='sd-wheel'") and "<svg" not in tag
    svg = base64.b64decode(tag.split("base64,")[1].split("'")[0]).decode()
    assert svg.startswith("<svg width='900' height='900'")
