# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Calendar rules, the Episcopal year, Lower Tanana spelling and the content tables."""
from __future__ import annotations

import os
import re
import unicodedata
from datetime import date

import pytest

import adfg
import episcopal as ep
import hebrew_rule as hr
from languages.lower_tanana import lore as lore
from languages.lower_tanana import words as lw
from languages.lower_tanana import lunar as lunar
from languages.lower_tanana import places as places
import rockart
from languages.lower_tanana import subsistence as sb

FAIRBANKS = lunar.Rules(lat=64.8378, lon=-147.7164, tz="America/Anchorage")


@pytest.fixture(scope="module")
def block():
    return lunar.build(FAIRBANKS, 2018, 2032)


def test_moons_have_29_or_30_days_and_follow_on(block):
    for a, b in zip(block.moons, block.moons[1:]):
        assert a.length in (29, 30), a
        assert (b.start - a.end).days == 1


def test_leap_years_are_the_hebrew_leap_years(block):
    for y in block.years():
        moons = block.year(y)
        assert len(moons) == (13 if hr.is_leap(hr.am_of_spring(y)) else 12), y
        if len(moons) == 13:
            assert moons[lw.LEAP_AFTER].key == "leap"


def test_nisan_moon_is_nearest_1_nisan(block):
    for y in block.years():
        nisan = next(m for m in block.year(y) if m.key == "m04")
        assert abs((nisan.start - hr.nisan_1(hr.am_of_spring(y))).days) <= 15


def test_hebrew_rule_known_dates():
    assert hr.nisan_1(5786) == date(2026, 3, 19)
    assert hr.nisan_1(5787) == date(2027, 4, 8)
    assert hr.is_leap(5787) and not hr.is_leap(5786)


def test_day_one_follows_the_new_moon(block):
    for m in block.moons:
        assert 1 <= (m.start - m.conj_date).days <= 4


def test_weekdays_start_on_monday():
    assert lunar.weekday(date(2026, 12, 7))["n"] == 2          # a Monday (the week starts on Sunday)
    assert lunar.weekday(date(2026, 12, 13))["n"] == 1         # a Sunday is Day 1
    assert lw.WEEKDAYS[2]["lit"] == "second day"   # Tuesday


def test_dark_rule_builds():
    b = lunar.build(lunar.Rules(64.8378, -147.7164, "America/Anchorage", start="dark"), 2026, 2027)
    assert all(m.length in (29, 30) for m in b.moons)


def test_lower_tanana_spelling():
    for s in lw.all_strings():
        assert unicodedata.is_normalized("NFC", s), s
        assert not re.search("[\u2018\u2019\u02bc]", s), f"curly apostrophe in {s!r}"
        assert "ł" not in s, f"use the looped ɬ in {s!r}"
    for w, _, _ in lore.CHURCH_WORDS:
        assert unicodedata.is_normalized("NFC", w) and "\u2019" not in w


def test_every_moon_has_subsistence_notes_with_sources():
    for key in lw.LEAP_ORDER:
        notes = sb.for_moon(key)
        assert len(notes) >= 2, key
        for act, text, src in notes:
            assert act in sb.ACTIVITY_LABEL and text and re.search(r"p\. \d", src), (key, src)


def test_motifs_exist():
    for key in lw.LEAP_ORDER:
        assert os.path.exists(rockart.path(lw.moon(key)["motif"])), key
    assert os.path.exists(rockart.path("raven_box"))


@pytest.mark.parametrize("year,easter", [(2025, date(2025, 4, 20)), (2026, date(2026, 4, 5)),
                                         (2027, date(2027, 3, 28)), (2038, date(2038, 4, 25))])
def test_easter(year, easter):
    assert ep.easter(year) == easter


def test_episcopal_transfers_and_seasons():
    assert ep.day(date(2026, 12, 29)).feasts[0][0].startswith("Saint John")
    assert any("Annunciation" in n for n, _ in ep.day(date(2027, 4, 5)).feasts)
    assert ep.advent_sunday(2026) == date(2026, 11, 29)
    assert ep.lectionary_year(date(2026, 12, 8)) == "B"
    assert ep.day(date(2026, 12, 25)).feasts[0][1] == "principal"


def test_presets_have_time_zones():
    for p in places.PRESETS:
        assert p["tz"] == "America/Anchorage" and 63 < p["lat"] < 66


def test_adfg_table_dates():
    rows = adfg.rows()
    assert len(rows) == 174
    for r in rows:
        for a, b in r.spans:
            assert date(2026, 1, 1) <= a <= b <= date(2027, 6, 30), r
    muskrat = [r for r in rows if r.category == "trapping" and r.species == "muskrat"]
    assert muskrat and muskrat[0].spans == ((date(2026, 9, 15), date(2027, 6, 10)),)
    assert adfg.spans("09-01; 11-21", "09-30; 11-27", "2026-27 (1 Jul 2026-30 Jun 2027)") == (
        (date(2026, 9, 1), date(2026, 9, 30)), (date(2026, 11, 21), date(2026, 11, 27)))
    assert adfg.spans("10-01", "last day of Feb", "2026-27") == ((date(2026, 10, 1), date(2027, 2, 28)),)
    assert adfg.spans("by emergency order", "by emergency order", "2026-27") == ()


def test_every_adfg_row_has_a_source():
    for r in adfg.rows():
        assert r.source_title and r.source_url.startswith("http"), r
