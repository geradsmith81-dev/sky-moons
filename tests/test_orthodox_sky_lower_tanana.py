# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Alaska Orthodox calendar, the Moon page's church lines, and the sky signs."""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from languages.lower_tanana import orthodox_compat as ox
from languages.lower_tanana import pages as pages
import orthodox as core_ox
import sky_engine as se


def _feasts(d):
    return [k for k, _r, _kind in ox.day(d).feasts]


def test_julian_dates_in_alaska():
    assert "nativity" in _feasts(date(2027, 1, 7))
    assert "theophany" in _feasts(date(2027, 1, 19))
    assert ox.julian_label(date(2027, 1, 7)) == "25 Dec O.S."
    saints = lambda d: [k for k, _r, _n in ox.day(d).saints]   # noqa: E731
    assert "s_herman_of_alaska" in saints(date(2026, 12, 26))
    # OCA: 27 October (Revised Julian); on the Julian calendar of the Diocese of Alaska, 9 November civil
    assert "s_olga_of_kwethluk" in saints(date(2026, 11, 9))
    assert {"s_saints_of_alaska", "s_juvenaly_alaska", "s_peter_aleut"} <= set(saints(date(2026, 10, 7)))


def test_orthodox_pascha():
    # Julian computus; known Orthodox Easter dates
    assert [core_ox.pascha(y) for y in (2024, 2025, 2026, 2027)] == [date(2024, 5, 5), date(2025, 4, 20),
                                                              date(2026, 4, 12), date(2027, 5, 2)]


def test_every_orthodox_name_has_a_summary():
    d, keys = date(2026, 1, 1), set(ox.GREAT_FASTS)
    while d.year == 2026:
        day = ox.day(d)
        keys |= {k for k, _r, _ in day.feasts + day.saints}
        d += timedelta(days=1)
    assert not [k for k in keys if not ox.text(k)]


def test_moon_page_lists_only_major_church_days():
    # Easter Day 2026 (Principal Feast) shows; the Third Sunday of Advent and a saint's day do not
    easter = " ".join(pages._major_lines(date(2026, 4, 5)))
    assert "Easter Day" in easter
    assert pages._major_lines(date(2026, 12, 13)) == []
    assert pages._major_lines(date(2026, 1, 8)) == []           # Harriet Bedell
    ortho = " ".join(pages._major_lines(date(2027, 1, 7), church=False, orthodox=True))
    assert "Nativity of Christ" in ortho


def test_crescent_tilt_extremes():
    # a spring evening crescent at Fairbanks lies back; tilt is in [0, 180]
    tilt = se.crescent_tilt(datetime(2026, 3, 20, 5, 30, tzinfo=timezone.utc), 64.84, -147.72)
    assert tilt is not None and 0 <= tilt <= 90
    assert se.crescent_reading(10) == "lying back" and se.crescent_reading(80) == "standing upright"


def test_moon_page_has_no_saints_days():
    # 11-20 November 2026: Martin of Tours, Charles Simeon, Margaret of Scotland, Hugh of Lincoln, Hilda,
    # Elizabeth of Hungary, Edmund: none may appear on the Moon page
    for day in (11, 12, 16, 17, 18, 19, 20):
        assert pages._major_lines(date(2026, 11, day), church=True, orthodox=True) == []


def test_subsistence_plants_and_sources():
    from languages.lower_tanana import subsistence as sb
    rows = [r for v in sb.BY_MOON.values() for r in v] + sb.plants()
    assert all(len(r) == 3 and r[0] in sb.ACTIVITY_LABEL and r[2] for r in rows)
    gathering = [k for k, v in sb.BY_MOON.items() if any(a == "gathering" for a, _t, _s in v)]
    assert len(gathering) >= 8                     # plant harvests through most of the year
    assert {a for a, _t, _s in sb.plants()} >= {"medicine", "materials"}
