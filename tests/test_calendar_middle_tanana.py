# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Calendar rules, the Episcopal year and its summaries, Middle Tanana spelling and flags, and the content tables."""
from __future__ import annotations

import os
import re
import unicodedata
from datetime import date, timedelta
from zoneinfo import ZoneInfo

import pytest

import adfg
import episcopal as ep
import episcopal_notes as en
from languages.middle_tanana import popups as pp
from languages.middle_tanana import theme as theme
from episcopal_data import CALENDAR
import hebrew_rule as hr
from languages.middle_tanana import lore as lore
from languages.middle_tanana import words as mw
from languages.middle_tanana import lunar as lunar
from languages.middle_tanana import places as places
import rockart
from languages.middle_tanana import subsistence as sb

FAIRBANKS = lunar.Rules(lat=64.8378, lon=-147.7164, tz="America/Anchorage")


@pytest.fixture(scope="module")
def block():
    return lunar.build(FAIRBANKS, 2018, 2032)


def test_moons_have_29_or_30_days_and_follow_on(block):
    for a, b in zip(block.moons, block.moons[1:]):
        assert a.length in (29, 30), a
        assert (b.start - a.end).days == 1


def test_years_are_12_or_13_moons_and_follow_on(block):
    for y in block.years():
        moons = block.year(y)
        assert len(moons) in (12, 13), y
        assert [m.pos for m in moons] == list(range(1, len(moons) + 1))
        assert [m.key for m in moons] == mw.order(len(moons) == 13), y
        if len(moons) == 13:
            assert moons[mw.LEAP_AFTER].key == "leap"


def test_year_starts_in_late_august_or_september(block):
    for y in block.years():
        first = block.year(y)[0]
        assert first.key == "s01"
        assert date(y - 1, 8, 10) <= first.start <= date(y - 1, 9, 20), (y, first.start)


def test_saa_tsidl_holds_the_december_solstice(block):
    assert lunar.Rules(64.8, -147.7, "America/Anchorage").leap == "solstice"
    for y in block.years():
        s = next(m for m in block.year(y) if m.key == mw.SOLSTICE_KEY)
        sol = lunar._solstice_date(y - 1, ZoneInfo("America/Anchorage"))
        assert s.start <= sol <= s.end, (y, s.start, s.end, sol)


def test_about_seven_long_years_in_nineteen(block):
    ys = block.years()[:19] if len(block.years()) >= 19 else block.years()
    long_years = sum(len(block.year(y)) == 13 for y in ys)
    assert abs(long_years - len(ys) * 7 / 19) <= 1.5, (long_years, len(ys))


def test_known_year_2026_27():
    b = lunar.build(FAIRBANKS, 2027, 2027)
    moons = b.year(2027)
    assert len(moons) == 13 and moons[1].key == "leap"
    m = b.moon_at(date(2026, 12, 8))
    assert m.year == 2027 and m.key == "s03"


def test_cycle_rule_places_the_march_moon_near_1_nisan():
    b = lunar.build(lunar.Rules(64.8378, -147.7164, "America/Anchorage", leap="cycle"), 2020, 2030)
    for y in b.years():
        march = next(m for m in b.year(y) if m.key == mw.SPRING_KEY)
        assert abs((march.start - hr.nisan_1(hr.am_of_spring(y))).days) <= 15, y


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
    assert mw.WEEKDAYS[2]["gloss"] == "second day"   # Tuesday
    assert mw.WEEKDAYS[6]["status"] == "attested"           # Saturday is in the lexicon


def test_dark_rule_builds():
    b = lunar.build(lunar.Rules(64.8378, -147.7164, "America/Anchorage", start="dark"), 2026, 2027)
    assert all(m.length in (29, 30) for m in b.moons)


def test_middle_tanana_spelling():
    for s in mw.all_strings():
        assert unicodedata.is_normalized("NFC", s), s
        assert not re.search("[\u2018\u2019\u02bc]", s), f"curly apostrophe in {s!r}"
        assert "\u026c" not in s, f"the lexicon writes the barred l (\u0142), not \u026c, in {s!r}"
    for w, _, _ in lore.CHURCH_WORDS:
        assert unicodedata.is_normalized("NFC", w) and "\u2019" not in w


def test_every_word_has_a_source_or_a_flag():
    for w in mw.all_words():
        assert w["status"] in mw.STATUS_LABEL, w
        if w["status"] == "attested":
            assert w["line"], w
            assert pp.flag(w) == ""
        else:
            assert "check" in pp.flag(w), w
            assert w["mt"] in mw.PARTS, f"no parts listed for {w['mt']!r}"
        if w["status"] == "derived":
            assert w["how"], w


def test_moons_cite_lexicon_lines():
    for key in mw.LEAP_ORDER:
        m = mw.moon(key)
        assert m["line"] and m["mt"] and m["greg"], key


def test_every_moon_has_subsistence_notes_with_sources():
    for key in mw.LEAP_ORDER:
        notes = sb.for_moon(key)
        assert len(notes) >= 2, key
        for act, text, src in notes:
            assert act in sb.ACTIVITY_LABEL and text and re.search(r"(p\. \d|l\. \d)", src), (key, src)


def test_motifs_exist():
    for key in mw.LEAP_ORDER:
        assert os.path.exists(rockart.path(mw.moon(key)["motif"])), key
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


def test_every_calendar_name_has_a_summary():
    for _, _, name, _ in CALENDAR:
        assert en.note(name), name


def test_seasons_feasts_and_devotions_have_summaries():
    d = date(2026, 1, 1)
    while d < date(2029, 1, 1):
        day = ep.day(d)
        names = [n for n, _ in day.feasts] + [n for n, _ in day.lesser] + [day.season]
        names += [day.sunday] if day.sunday else []
        names += day.devotion.split("; ") if day.devotion else []
        for n in names:
            assert en.note(n), (d, n)
        d = date.fromordinal(d.toordinal() + 1)
    for s in ("Advent", "Christmas", "Epiphany", "Lent", "Holy Week", "Easter", "Pentecost"):
        assert s in en.SEASONS


def test_church_name_opens_a_popup():
    html_ = pp.church_name("Ash Wednesday")
    assert "<details" in html_ and "Lent" in html_
    assert pp.church_name("not a feast") == "not a feast"


def _contrast(a: str, b: str) -> float:
    def lum(h):
        c = [int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def test_text_contrast_is_at_least_7_to_1():
    for fg in (theme.INK, theme.MUTED, theme.OCHRE):
        for bg in (theme.ICE, theme.BIRCH, theme.SNOW):
            assert _contrast(fg, bg) >= 7.0, (fg, bg, round(_contrast(fg, bg), 2))
    assert _contrast(theme.INK, theme.NIGHT) >= 7.0 and _contrast(theme.MUTED, theme.NIGHT) >= 7.0
    assert _contrast("#ffffff", theme.RIM) >= 7.0


def test_adfg_groups_name_middle_tanana_country():
    from languages.middle_tanana import pack
    assert any("Salcha" in w for g in pack.ADFG["groups"].values() for w in g)
    assert "20D" in pack.ADFG["gap"]


# ------------------------------------------------------------------ Alaska Orthodox calendar
import orthodox as ox  # noqa: E402
from languages.middle_tanana import pages  # noqa: E402


@pytest.mark.parametrize("year,pascha", [(2025, date(2025, 4, 20)), (2026, date(2026, 4, 12)),
                                         (2027, date(2027, 5, 2)), (2028, date(2028, 4, 16))])
def test_orthodox_pascha(year, pascha):
    assert ox.pascha(year) == pascha


def test_alaska_orthodox_fixed_days_are_julian():
    names = lambda d: {it.key for it in ox.day(d).items}
    assert "nativity" in names(date(2027, 1, 7))            # 25 Dec (Julian)
    assert "theophany" in names(date(2027, 1, 19))          # 6 Jan (Julian)
    assert "s_herman_of_alaska" in names(date(2026, 12, 26))
    assert "s_herman_of_alaska" in names(date(2026, 8, 22))
    assert "s_saints_of_alaska" in names(date(2026, 10, 7))
    assert "s_olga_of_kwethluk" in names(date(2026, 11, 9))
    assert "s_jacob_netsvetov" in names(date(2026, 8, 8))
    assert ox.day(date(2026, 12, 8)).fast.key == "nativity_fast"
    assert ox.day(date(2026, 12, 8)).fast.end == date(2027, 1, 6)


def test_every_orthodox_item_has_a_summary():
    for y in (2026, 2027, 2028):
        for _, it in ox.year(y):
            assert it.text and it.name, it.key


def test_moon_page_lists_only_major_church_days():
    ctx = {"church": True, "orthodox": True}
    sunday = pages._major_church_lines(ctx, date(2026, 12, 13))       # Third Sunday of Advent
    assert sunday == []
    christmas = " ".join(pages._major_church_lines(ctx, date(2026, 12, 25)))
    assert "Principal Feast" in christmas
    orth = " ".join(pages._major_church_lines(ctx, date(2027, 1, 7)))
    assert "Orthodox" in orth and "Nativity of Christ" in orth
    nicholas = " ".join(pages._major_church_lines(ctx, date(2026, 12, 6)))   # a lesser feast on a Sunday
    assert "Nicholas" not in nicholas


def test_cannon_notes_cite_pages():
    for text, src in lore.MOON_SIGNS + lore.SOLSTICE:
        assert re.search(r"Cannon 2021 pp?\. \d", src), src
    for w in mw.SKY_WORDS.values():
        assert w["line"] and w["cannon"].startswith("p. ")


def test_church_statement_follows_williams_2009():
    # corrected against Williams, "The Comity Agreement" (2009): the mid-1880s plan gave the Yukon valley,
    # which includes the Tanana, to the Episcopal Church
    s = pages.CHURCH_STATEMENT
    for w in ("Comity Plan", "mid-1880s", "Episcopal Church", "Yukon", "Orthodox"):
        assert w in s, w
    assert "in 1885" not in s and "Episcopalian" not in s


def test_julian_date_label_round_trips():
    assert ox.julian_label(date(2027, 1, 7)) == "25 Dec"       # Nativity of Christ
    assert ox.julian_label(date(2026, 12, 26)) == "13 Dec"     # St Herman
    d = date(1900, 3, 14)
    while d < date(2100, 3, 1):
        assert ox.julian_to_civil(*ox.civil_to_julian(d)) == d
        d += timedelta(days=30)


def test_mishler_notes_cite_pages():
    from languages.middle_tanana import subsistence as sb
    rows = list(sb.ROUND) + [(t, s) for n in sb.BY_MOON.values() for _, t, s in n]
    rows += list(lore.CHURCH_HISTORY) + list(lore.ORTHODOX_HISTORY)
    mishler = [s for _, s in rows if "Mishler" in s]
    assert len(mishler) >= 20
    for s in mishler:
        assert re.search(r"Mishler 1986 pp?\. \d", s), s
    for w in mw.FISH_WORDS.values():
        assert w["line"] and w["status"] == "attested" and re.search(r"p\. \d+$", w["mishler"]), w


def test_plant_notes_cite_pages_and_labels_exist():
    from languages.middle_tanana import subsistence as sb
    for t, s in sb.PLANTS:
        assert re.search(r"(pp?\. \d|l\. \d)", s), s
    for notes in sb.BY_MOON.values():
        for act, t, s in notes:
            assert act in sb.ACTIVITY_LABEL, act
            assert re.search(r"(pp?\. \d|ll?\. \d)", s), s
    assert len(mw.PLANT_WORDS) >= 20 and all(w["line"] and w["status"] == "attested" for w in mw.PLANT_WORDS)
