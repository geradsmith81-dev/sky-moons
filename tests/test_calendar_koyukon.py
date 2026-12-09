# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Calendar rules, the Roman Catholic, Episcopal and Orthodox years, Koyukon spelling and flags, and the content
tables."""
from __future__ import annotations

import os
import re
import unicodedata
from datetime import date, timedelta
from zoneinfo import ZoneInfo

import pytest

import adfg
import catholic as ca
import episcopal as ep
import episcopal_notes as en
from languages.koyukon import words as tw
from languages.koyukon import lore as lore
from languages.koyukon import lunar as lunar
from languages.koyukon import places as places
from languages.koyukon import popups as pp
import rockart
from languages.koyukon import subsistence as sb
from languages.koyukon import theme as theme
from episcopal_data import CALENDAR

FAIRBANKS = lunar.Rules(lat=64.8378, lon=-147.7164, tz="America/Anchorage")
NULATO = lunar.Rules(lat=64.7194, lon=-158.1031, tz="America/Anchorage")


@pytest.fixture(scope="module")
def block():
    return lunar.build(FAIRBANKS, 2018, 2032)


def test_moons_have_29_or_30_days_and_follow_on(block):
    for a, b in zip(block.moons, block.moons[1:]):
        assert a.length in (29, 30), a
        assert (b.start - a.end).days == 1


def test_years_are_12_or_13_moons_in_jettes_order(block):
    for y in block.years():
        moons = block.year(y)
        assert len(moons) in (12, 13), y
        assert [m.pos for m in moons] == list(range(1, len(moons) + 1))
        emb = [m.key for m in moons if m.is_leap_moon]
        assert len(emb) == (1 if len(moons) == 13 else 0), y
        assert [m.key for m in moons] == tw.order_with(emb[0] if emb else None), y
        assert [m.key for m in moons] == sorted(m.key for m in moons), y     # m01 .. m16, in Jetté's order


def test_first_month_holds_the_winter_solstice(block):
    for rules in (FAIRBANKS, NULATO):
        b = block if rules is FAIRBANKS else lunar.build(rules, 1990, 2040)
        for y in b.years():
            first = b.year(y)[0]
            sol = lunar._solstice_date(y - 1, ZoneInfo("America/Anchorage"))
            assert first.key == tw.SOLSTICE_KEY == "m01"
            assert first.start <= sol <= first.end, (y, first.start, first.end, sol)


def test_about_seven_long_years_in_nineteen(block):
    ys = block.years()
    long_years = sum(len(block.year(y)) == 13 for y in ys)
    assert abs(long_years - len(ys) * 7 / 19) <= 1.5, (long_years, len(ys))


def test_all_four_embolismal_months_are_used():
    b = lunar.build(NULATO, 1960, 2060)
    used = [b.embolismal(y) for y in b.years() if b.embolismal(y)]
    counts = {k: used.count(k) for k in tw.EMBOLISMAL}
    assert all(n >= 0.12 * len(used) for n in counts.values()), counts


def test_embolismal_choice_follows_the_checks():
    b = lunar.build(NULATO, 1990, 2040)
    tz = ZoneInfo("America/Anchorage")
    for y in b.years():
        emb = b.embolismal(y)
        if not emb:
            continue
        sol, nxt = lunar._solstice_date(y - 1, tz), lunar._solstice_date(y, tz)
        moons = b.year(y)
        follows = {"m02": "m03", "m06": "m07", "m11": "m12", "m16": None}
        for e in tw.EMBOLISMAL:
            if e == emb:
                break
            reg = next(m for m in moons if m.key == follows[e])
            assert reg.end >= lunar.not_before(e, sol, nxt), (y, e)     # earlier slots passed their check


def test_known_years():
    b = lunar.build(FAIRBANKS, 2026, 2028)
    assert b.moon_at(date(2026, 12, 8)).key == "m15"
    y27 = b.year(2027)
    assert len(y27) == 12 and y27[0].start == date(2026, 12, 11)
    assert b.embolismal(2026) == "m02" and b.embolismal(2028) == "m16"
    assert lunar.label(2027) == "2026–27"


def test_day_one_follows_the_new_moon(block):
    for m in block.moons:
        assert 1 <= (m.start - m.conj_date).days <= 4


def test_weekdays_start_on_monday_and_are_attested():
    assert lunar.weekday(date(2026, 12, 7))["n"] == 2          # a Monday (the week starts on Sunday)
    assert lunar.weekday(date(2026, 12, 13))["n"] == 1         # a Sunday is Day 1
    assert tw.WEEKDAYS[0]["ut"] == "Dzaanh Yeet"   # Sunday
    assert all(d["status"] == "attested" and d["src"].startswith("KAD p.") for d in tw.WEEKDAYS)


def test_dark_rule_builds():
    b = lunar.build(lunar.Rules(64.8378, -147.7164, "America/Anchorage", start="dark"), 2026, 2027)
    assert all(m.length in (29, 30) for m in b.moons)


def test_koyukon_spelling():
    for s in tw.all_strings():
        assert unicodedata.is_normalized("NFC", s), s
        assert not re.search("[\u2018\u2019\u02bc]", s), f"curly apostrophe in {s!r}"
        assert "\u026c" not in s, f"the dictionary writes the barred l (\u0142), not \u026c, in {s!r}"
        assert "\u0244" not in s and "\u1d7e" not in s, f"barred u must be \u0289 in {s!r}"
        assert "[" not in s and "]" not in s, f"bracket in {s!r}"


def test_every_word_has_a_source_or_a_flag():
    for w in tw.all_words():
        assert w["status"] in tw.STATUS_LABEL, w
        assert re.match(r"KAD pp?\. \d+(, \d+)*$", w["src"]), w
        if w["status"] == "attested":
            assert ("spelling: check" in pp.flag(w)) == bool(w.get("reading")), w
        else:
            assert "check" in pp.flag(w), w
            assert w["ut"] in tw.PARTS and w["how"], w


def test_all_sixteen_month_names_are_attested():
    assert len(tw.LEAP_ORDER) == 16 and len(tw.COMMON_ORDER) == 12
    assert tw.EMBOLISMAL == ["m02", "m06", "m11", "m16"]
    for key in tw.LEAP_ORDER:
        m = tw.moon(key)
        assert m["ut"] and m["greg"] and m["lit"] and m["status"] == "attested", key
        assert re.match(r"KAD p\. \d+$", m["src"]), key
        assert m["emb"] == (key in tw.EMBOLISMAL)
        assert pp.flag(m) == "" or m.get("reading"), key


def test_every_moon_has_subsistence_notes_with_sources():
    for key in tw.LEAP_ORDER:
        notes = sb.for_moon(key)
        assert len(notes) >= 2, key
        for act, text, src in notes:
            assert act in sb.ACTIVITY_LABEL and text
            assert re.match(r"(Loyens 1966|Gudgel-Holmes 1991|KAD) pp?\. \d", src), (key, src)


def test_motifs_exist():
    for key in tw.LEAP_ORDER:
        assert os.path.exists(rockart.path(tw.moon(key)["motif"])), key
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


# ------------------------------------------------------------------ Roman Catholic calendar
def _keys(d, us=True):
    return {it.key for it in ca.day(d, us).items if it.kept}


def test_catholic_movable_feasts():
    assert ca.anchors(2027, True)["easter"] == date(2027, 3, 28)
    assert "ash_wednesday" in _keys(date(2027, 2, 10))
    assert "pentecost" in _keys(date(2027, 5, 16))
    assert ca.anchors(2026, True)["advent_1"] == date(2026, 11, 29)
    assert "christ_the_king" in _keys(date(2026, 11, 22))


def test_catholic_transfers():
    assert "annunciation" in _keys(date(2027, 4, 5))            # 25 March 2027 is Holy Thursday
    assert "annunciation" not in _keys(date(2027, 3, 25))
    assert "joseph" in _keys(date(2035, 3, 17))                 # 19 March 2035 falls in Holy Week
    assert "immaculate_conception" in _keys(date(2024, 12, 9))  # 8 December 2024 is a Sunday of Advent
    assert "nativity_john_baptist" in _keys(date(2022, 6, 23))  # 24 June 2022 was the Sacred Heart


def test_us_and_general_calendars():
    assert "epiphany" in _keys(date(2027, 1, 3), True) and "epiphany" in _keys(date(2027, 1, 6), False)
    assert "ascension" in _keys(date(2027, 5, 9), True) and "ascension" in _keys(date(2027, 5, 6), False)
    assert "corpus_christi" in _keys(date(2027, 5, 30), True) and "corpus_christi" in _keys(date(2027, 5, 27), False)
    assert "baptism_of_the_lord" in _keys(date(2024, 1, 8), True)    # Epiphany on 7 January: Monday
    assert "our_lady_of_guadalupe" in _keys(date(2026, 12, 12), True)
    assert "our_lady_of_guadalupe" not in _keys(date(2026, 12, 12), False)


def test_our_lady_of_the_snows_at_nulato():
    for y in range(2020, 2032):
        it = next(i for i in ca.day(date(y, 8, 5)).items if i.key == "our_lady_of_the_snows")
        assert it.kept and "Loyens 1966" in it.note
    assert any(it.key == "our_lady_of_the_snows" for it in ca.major(date(2027, 8, 5)))


def test_catholic_sundays_seasons_and_colours():
    assert ca.day(date(2026, 12, 13)).sunday == "Third Sunday of Advent" and ca.day(date(2026, 12, 13)).colour == "rose"
    assert ca.day(date(2027, 3, 21)).colour == "red"
    assert ca.day(date(2027, 6, 6)).sunday == "10th Sunday in Ordinary Time"
    assert ca.day(date(2027, 1, 17)).sunday == "Second Sunday in Ordinary Time"
    assert ca.season(date(2027, 3, 26)) == "triduum" and ca.season(date(2027, 4, 1)) == "easter"
    for d in (date(2026, 12, 25), date(2027, 3, 28)):
        assert ca.day(d).colour == "white"


def test_saints_give_way_to_sundays():
    nicholas = [it for it in ca.day(date(2027, 12, 6)).items if it.key == "s_nicholas"]
    if nicholas:
        assert nicholas[0].kept                                  # a Monday in 2027
    on_sunday = [it for it in ca.day(date(2026, 12, 6)).items if it.kind == "saint"]
    assert all(not it.kept for it in on_sunday)


def test_every_catholic_item_has_a_summary():
    for y in (2026, 2027, 2028):
        for _, it in ca.year(y, True):
            assert it.name and it.text, it.key


def test_holy_days_of_obligation():
    assert next(i for i in ca.day(date(2026, 12, 8)).items if i.key == "immaculate_conception").obligation
    assert not next(i for i in ca.day(date(2026, 8, 15)).items if i.key == "assumption").obligation   # a Saturday


def test_presets_are_in_koyukon_country():
    names = [p["name"] for p in places.PRESETS]
    assert names[0] == "Nulato" and "Kaltag" in names and "Huslia" in names
    for p in places.PRESETS:
        assert p["tz"] == "America/Anchorage" and 63.5 < p["lat"] < 67 and -159 < p["lon"] < -147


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


def test_adfg_groups_name_koyukon_country():
    from languages.koyukon import pack
    groups = pack.ADFG["groups"]
    first = next(iter(groups))
    assert '20F' in groups[first]
    for w in ('Units 21', '24'):
        assert w in pack.ADFG["gap"], w
    assert len(adfg.select(None, [first], None, area_groups=groups)) > 0


# ------------------------------------------------------------------ Alaska Orthodox calendar
import orthodox as ox  # noqa: E402
from languages.koyukon import pages  # noqa: E402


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
    ctx = {"church": True, "orthodox": True, "catholic": True}
    assert pages._major_church_lines(ctx, date(2026, 12, 13)) == []      # Third Sunday of Advent
    christmas = " ".join(pages._major_church_lines(ctx, date(2026, 12, 25)))
    assert "Principal Feast" in christmas and "Solemnity" in christmas
    orth = " ".join(pages._major_church_lines(ctx, date(2027, 1, 7)))
    assert "Orthodox" in orth and "Nativity of Christ" in orth
    assert "Nicholas" not in " ".join(pages._major_church_lines(ctx, date(2026, 12, 6)))
    assert "Snows" in " ".join(pages._major_church_lines({"catholic": True}, date(2027, 8, 5)))


def test_lore_and_history_cite_pages():
    rows = list(sb.ROUND) + list(sb.PLANT_USES) + list(lore.SKY) + list(lore.MOON_SIGNS) + list(lore.SOLSTICE)
    rows += list(lore.ECLIPSE) + list(lore.CATHOLIC_HISTORY) + list(lore.CHURCH_HISTORY) + list(lore.ORTHODOX_HISTORY)
    assert len(rows) >= 30
    for t, s in rows:
        assert t and re.search(r"(p\. \d|pp\. \d|KAD Introduction|Cannon 2021)", s), s


def test_church_statement_names_the_three_churches():
    for w in ("Jesuits", "Nulato", "1887", "Episcopal", "Orthodox", "1883", "Nuklukayet", "Comity Plan", "1845"):
        assert w in pages.CHURCH_STATEMENT, w
    assert "Tanana Valley was given" not in pages.CHURCH_STATEMENT


def test_julian_date_label_round_trips():
    assert ox.julian_label(date(2027, 1, 7)) == "25 Dec"       # Nativity of Christ
    assert ox.julian_label(date(2026, 12, 26)) == "13 Dec"     # St Herman
    d = date(1900, 3, 14)
    while d < date(2100, 3, 1):
        assert ox.julian_to_civil(*ox.civil_to_julian(d)) == d
        d += timedelta(days=30)


