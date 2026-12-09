# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Calendar of the Church Year of the Episcopal Church, for any civil date.

Rules from "The Calendar of the Church Year" (Book of Common Prayer 1979, pp. 15-33, as reprinted in Lesser
Feasts and Fasts 2024, pp. 3-6):

* Easter Day is the first Sunday after the full moon that falls on or after 21 March (the ecclesiastical, or
  table, full moon of the Gregorian calendar; computed here with the "anonymous Gregorian" algorithm, Meeus,
  Astronomical Algorithms, ch. 8). Ash Wednesday, Ascension Day, the Day of Pentecost and Trinity Sunday follow.
* Advent Sunday is the fourth Sunday before Christmas Day.
* Principal Feasts: Easter Day, Ascension Day, the Day of Pentecost, Trinity Sunday, All Saints' Day (1 Nov),
  Christmas Day (25 Dec) and the Epiphany (6 Jan).
* Holy Days (feasts of our Lord and other major feasts) on fixed dates. When one falls on a Sunday it moves to
  the Monday, except the Holy Name, the Presentation and the Transfiguration, which take the Sunday. Major
  feasts that fall in Holy Week or Easter Week move to the week after the Second Sunday of Easter, in order; one
  that falls on Ash Wednesday moves to the next day.
* Commemorations (lesser feasts) are kept only on days with no Sunday, Principal Feast or Holy Day, and not in
  Holy Week or Easter Week.
Sunday names follow the Revised Common Lectionary as used by the Episcopal Church (Propers 1-29 after
Pentecost: Proper n is the Sunday closest to 11 May + 7(n-1) days). Colors are the customary ones; the Prayer
Book does not prescribe colors.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from functools import lru_cache

from episcopal_data import CALENDAR

PRINCIPAL_FIXED = {(1, 6), (11, 1), (12, 25)}
LORD_FEASTS = {(1, 1), (2, 2), (3, 25), (5, 31), (6, 24), (8, 6), (9, 14)}
SUNDAY_PRECEDENCE = {(1, 1), (2, 2), (8, 6)}            # take precedence of a Sunday
MAJOR_FEASTS = {(1, 18), (1, 25), (2, 24), (3, 19), (4, 25), (5, 1), (6, 11), (6, 29), (7, 4), (7, 22),
                (7, 25), (8, 15), (8, 24), (9, 21), (9, 29), (10, 18), (10, 23), (10, 28), (11, 30), (12, 21),
                (12, 26), (12, 27), (12, 28)}

COLOURS = {"white": "#f7f3e8", "violet": "#6b3f8f", "blue": "#2f5d9c", "red": "#b3262d", "green": "#2f7a3d",
           "black": "#1d1d1d", "rose": "#d17b9a"}


@dataclass
class Day:
    date: date
    season: str
    colour: str
    sunday: str = ""                       # name of the Sunday or principal feast
    feasts: list = field(default_factory=list)     # (name, rank) rank: principal | lord | major | fast
    lesser: list = field(default_factory=list)     # (name, trial)
    notes: list = field(default_factory=list)      # e.g. "transferred from ..."
    devotion: str = ""                     # Lenten weekday, Friday, Ember or Rogation day

    def title(self) -> str:
        if self.feasts:
            return self.feasts[0][0]
        if self.sunday:
            return self.sunday
        return ""


def easter(year: int) -> date:
    """Western (Gregorian) Easter Day."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month, day = divmod(h + l_ - 7 * m + 114, 31)
    return date(year, month, day + 1)


def advent_sunday(year: int) -> date:
    """First Sunday of Advent: the fourth Sunday before Christmas Day."""
    xmas = date(year, 12, 25)
    last_sunday_before = xmas - timedelta(days=(xmas.isoweekday() % 7) or 7)
    return last_sunday_before - timedelta(weeks=3)


def thanksgiving(year: int) -> date:
    d = date(year, 11, 1)
    first_thu = d + timedelta(days=(3 - d.weekday()) % 7)
    return first_thu + timedelta(weeks=3)


def lectionary_year(d: date) -> str:
    """Revised Common Lectionary Sunday cycle (A, B, C); the church year begins on Advent Sunday."""
    y = d.year + (1 if d >= advent_sunday(d.year) else 0)
    return "ABC"[(y - 2023) % 3]       # Advent 2022 began Year A (the year that ends in 2023)


def office_year(d: date) -> str:
    """Daily Office lectionary: Year One begins on Advent Sunday before odd-numbered years."""
    y = d.year + (1 if d >= advent_sunday(d.year) else 0)
    return "One" if y % 2 == 1 else "Two"


def _ordinal(n: int) -> str:
    return ["", "First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth"][n]


@lru_cache(maxsize=64)
def _fixed_by_date() -> dict:
    out: dict = {}
    for m, d, name, trial in CALENDAR:
        out.setdefault((m, d), []).append((name, trial))
    return out


@lru_cache(maxsize=16)
def year_table(year: int) -> dict:
    """{date: Day} for every day of the civil year."""
    e = easter(year)
    ash = e - timedelta(days=46)
    palm = e - timedelta(days=7)
    asc = e + timedelta(days=39)
    pent = e + timedelta(days=49)
    trin = e + timedelta(days=56)
    adv = advent_sunday(year)
    adv_prev = advent_sunday(year - 1)
    epiph = date(year, 1, 6)
    first_after_epiph = epiph + timedelta(days=7 - epiph.isoweekday() % 7)      # the Sunday after 6 January
    holy_week = {palm + timedelta(days=i) for i in range(7)}
    easter_week = {e + timedelta(days=i) for i in range(7)}

    days = {}
    d = date(year, 1, 1)
    while d.year == year:
        days[d] = Day(d, *_season(d, e, ash, palm, pent, trin, adv, adv_prev))
        d += timedelta(days=1)

    def add(dd, name, rank):
        if dd in days:
            days[dd].feasts.append((name, rank))

    # movable principal feasts and fasts
    add(e, "Easter Day: The Sunday of the Resurrection", "principal")
    add(asc, "Ascension Day", "principal")
    add(pent, "The Day of Pentecost", "principal")
    add(trin, "Trinity Sunday", "principal")
    add(ash, "Ash Wednesday", "fast")
    add(e - timedelta(days=2), "Good Friday", "fast")
    add(e - timedelta(days=3), "Maundy Thursday", "holy_week")
    add(e - timedelta(days=1), "Holy Saturday", "holy_week")
    add(palm, "The Sunday of the Passion: Palm Sunday", "holy_week")
    add(thanksgiving(year), "Thanksgiving Day", "major")

    # Sundays
    for dd, day in days.items():
        if dd.isoweekday() != 7:
            continue
        day.sunday = _sunday_name(dd, e, ash, palm, pent, trin, adv, adv_prev, epiph, first_after_epiph)

    # fixed holy days, with transfers
    fixed = _fixed_by_date()
    pending = []                     # major feasts moved out of Holy Week / Easter Week
    moved = []                       # (name, rank, original date, reason): to the first open day after it
    for (m, dd_), entries in sorted(fixed.items()):
        try:
            dd = date(year, m, dd_)
        except ValueError:
            continue                 # 29 February in a common year
        for name, trial in entries:
            key = (m, dd_)
            if key in PRINCIPAL_FIXED:
                add(dd, name, "principal")
            elif key in LORD_FEASTS or key in MAJOR_FEASTS:
                rank = "lord" if key in LORD_FEASTS else "major"
                if dd in holy_week or dd in easter_week:
                    pending.append((name, rank, dd))
                elif dd == ash:
                    moved.append((name, rank, dd, "from Ash Wednesday"))
                elif dd.isoweekday() == 7 and key not in SUNDAY_PRECEDENCE:
                    moved.append((name, rank, dd, f"from Sunday {dd:%d %B}"))
                else:
                    add(dd, name, rank)
            elif dd in days:
                days[dd].lesser.append((name, trial))

    def is_open(dd):
        return (dd in days and dd.isoweekday() != 7 and dd != ash
                and not any(r in ("principal", "lord", "major", "fast", "holy_week") for _, r in days[dd].feasts))

    # Sunday and Ash Wednesday transfers: the first convenient open day
    for name, rank, orig, why in moved:
        tgt = orig + timedelta(days=1)
        while tgt in days and not is_open(tgt):
            tgt += timedelta(days=1)
        if tgt in days:
            add(tgt, name, rank)
            days[tgt].notes.append(f"{name}: transferred {why}")
    # Holy Week and Easter Week: the week after the Second Sunday of Easter, in order
    slot = e + timedelta(days=8)
    for name, rank, orig in pending:
        while slot in days and not is_open(slot):
            slot += timedelta(days=1)
        if slot in days:
            add(slot, name, rank)
            days[slot].notes.append(f"{name}: transferred from {orig:%d %B} (Holy Week or Easter Week)")
        slot += timedelta(days=1)

    # lesser feasts give way to Sundays, principal feasts, holy days, Holy Week and Easter Week
    for dd, day in days.items():
        if day.lesser and (dd.isoweekday() == 7 or dd in holy_week or dd in easter_week
                           or any(r in ("principal", "lord", "major", "fast") for _, r in day.feasts)):
            day.notes += [f"Not observed this year: {n}" for n, _ in day.lesser]
            day.lesser = []

    # days of special devotion, Ember and Rogation days
    for dd, day in days.items():
        if ash <= dd < e and dd.isoweekday() != 7 and (dd.month, dd.day) != (3, 25):
            day.devotion = "Weekday of Lent" if dd < palm else "Holy Week"
        elif (dd.isoweekday() == 5 and day.season not in ("Christmas", "Easter")
              and not any(r == "lord" for _, r in day.feasts)):
            day.devotion = "Friday: a day of special devotion"
    # Ember Days: the Wednesday, Friday and Saturday after the First Sunday in Lent, the Day of Pentecost,
    # Holy Cross Day (14 September) and 13 December
    for base in (ash + timedelta(days=4), pent, date(year, 9, 14), date(year, 12, 13)):
        wed = base + timedelta(days=(2 - base.weekday()) % 7 or 7)
        for k in (0, 2, 3):
            dd = wed + timedelta(days=k)
            if dd in days:
                days[dd].devotion = (days[dd].devotion + "; " if days[dd].devotion else "") + "Ember Day"
    for k in (36, 37, 38):          # Monday, Tuesday and Wednesday before Ascension Day (Easter + 39)
        dd = e + timedelta(days=k)
        if dd in days:
            days[dd].devotion = (days[dd].devotion + "; " if days[dd].devotion else "") + "Rogation Day"
    return days


def _season(d, e, ash, palm, pent, trin, adv, adv_prev):
    if d >= date(d.year, 12, 25):
        return "Christmas", "white"
    if d >= adv:
        return "Advent", "blue"
    if d < date(d.year, 1, 6):
        return "Christmas", "white"
    if d == date(d.year, 1, 6):
        return "Epiphany", "white"
    if d < ash:
        return "Season after the Epiphany", "green"
    if d < palm:
        return "Lent", "violet"
    if d < e:
        return "Holy Week", "red"
    if d < pent:
        return "Easter", "white"
    if d == pent:
        return "Pentecost", "red"
    return "Season after Pentecost", "green"


def _sunday_name(d, e, ash, palm, pent, trin, adv, adv_prev, epiph, first_after_epiph):
    if d == date(d.year, 12, 25):
        return "Christmas Day"
    if d > date(d.year, 12, 25):
        return "The First Sunday after Christmas Day"
    if d >= adv:
        return f"The {_ordinal((d - adv).days // 7 + 1)} Sunday of Advent"
    if d < epiph:
        return "The Second Sunday after Christmas Day" if d.day >= 2 else "The First Sunday after Christmas Day"
    if d < ash:
        n = (d - first_after_epiph).days // 7 + 1
        if d + timedelta(days=7) > ash:
            return "The Last Sunday after the Epiphany"
        if n == 1:
            return "The First Sunday after the Epiphany: The Baptism of Our Lord"
        return f"The {_ordinal(n)} Sunday after the Epiphany"
    if d < palm:
        return f"The {_ordinal((d - ash).days // 7 + 1)} Sunday in Lent"
    if d == palm:
        return "The Sunday of the Passion: Palm Sunday"
    if d == e:
        return "Easter Day"
    if d < pent:
        return f"The {_ordinal((d - e).days // 7 + 1)} Sunday of Easter"
    if d == pent:
        return "The Day of Pentecost"
    if d == trin:
        return "Trinity Sunday"
    if d + timedelta(days=7) >= adv:
        return "The Last Sunday after Pentecost: Christ the King (Proper 29)"
    base = date(d.year, 5, 11)
    n = round((d - base).days / 7) + 1
    after = (d - pent).days // 7
    return f"Proper {n} (the {_ordinal_word(after)} Sunday after Pentecost)"


def _ordinal_word(n: int) -> str:
    if 10 <= n % 100 <= 20:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def day(d: date) -> Day:
    return year_table(d.year)[d]
