# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Alaska Orthodox year: Pascha, the Great Feasts, the fasts and the saints' days on civil dates.

Fixed feasts are Julian dates (the Old Calendar of the Diocese of Sitka and Alaska), converted to the civil
(Gregorian) calendar. Pascha follows the Orthodox rule: the Sunday after the Julian paschal full moon of the
19-year cycle, computed on the Julian calendar (Meeus, Astronomical Algorithms, ch. 8) and converted. The data
are in orthodox_data.py. The results are compared with Sky Paschalion in docs/VALIDATION.md.

day(d) -> OrthoDay with the feasts and saints of a civil date, the fast it falls in, and short labels.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from functools import lru_cache

import orthodox_data as od

CALENDAR_NOTE = ("Alaska Orthodox dates: Orthodox Church in America, Diocese of Sitka and Alaska, which keeps the "
                 "Julian (Old) calendar. Civil dates are 13 days after the Julian dates (1900-2099).")
CREDIT = ("Dates and summaries from Sky Paschalion (feasts and saints of the Orthodox Church in America), with the "
          "Alaskan saints from the Orthodox Church in America (oca.org).")

RANK_LABEL = {"feast_of_feasts": "Feast of Feasts", "great_feast": "Great Feast", "great": "Feast",
              "great_fast": "Fast", "fast_day": "Fast day", "commemoration": "Commemoration",
              "major": "Saint", "saint": "Saint"}
MAJOR_RANKS = ("feast_of_feasts", "great_feast", "great_fast", "fast_day")


def julian_to_civil(y: int, m: int, d: int) -> date:
    """A Julian calendar date as a civil (Gregorian) date."""
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    jdn = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
    return date.fromordinal(jdn - 1721425)


def _julian_valid(y: int, m: int, d: int) -> bool:
    if m == 2:
        return d <= (29 if y % 4 == 0 else 28)
    return d <= (31 if m in (1, 3, 5, 7, 8, 10, 12) else 30)


def pascha(year: int) -> date:
    """Orthodox Pascha of a civil year, as a civil date."""
    a, b, c = year % 4, year % 7, year % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month = (d + e + 114) // 31
    day = (d + e + 114) % 31 + 1
    return julian_to_civil(year, month, day)


def _fixed_in(m: int, d: int, gy: int) -> list[tuple[date, int]]:
    """(civil date, Julian year) pairs in civil year gy for Julian month/day (m, d)."""
    out = []
    for y in (gy - 1, gy):
        if _julian_valid(y, m, d):
            g = julian_to_civil(y, m, d)
            if g.year == gy:
                out.append((g, y))
    return out


@dataclass
class Item:
    key: str
    name: str
    rank: str
    kind: str                 # feast, fast, commemoration, saint
    text: str
    note: str = ""
    end: date | None = None   # last day of a fast


@dataclass
class OrthoDay:
    d: date
    items: list = field(default_factory=list)   # Items that fall on d (a fast only on its first day)
    fast: Item | None = None                    # the fast period d falls in, if any


@lru_cache(maxsize=None)
def year(gy: int) -> tuple:
    """((date, Item), ...) for civil year gy, sorted; fasts on their first day with their end date."""
    out = []
    p = pascha(gy)
    for e in od.FIXED:
        for g, jy in _fixed_in(e["month"], e["day"], gy):
            end = None
            if e.get("end"):
                em, ed = e["end"]
                end = julian_to_civil(jy if (em, ed) >= (e["month"], e["day"]) else jy + 1, em, ed)
            out.append((g, Item(e["key"], e["name"], e["rank"], e["kind"], e["text"], e.get("note", ""), end)))
    for e in od.MOVABLE:
        g = p + timedelta(days=e["offset"])
        if g.year != gy:
            continue
        end = None
        if e.get("days"):
            end = g + timedelta(days=e["days"] - 1)
        elif e.get("end_fixed"):
            em, ed = e["end_fixed"]
            end = julian_to_civil(gy, em, ed)
            if end < g:
                continue                      # the fast vanishes in that year
        out.append((g, Item(e["key"], e["name"], e["rank"], e["kind"], e["text"], e.get("note", ""), end)))
    for s in od.SAINTS:
        if "offset" in s:
            ds = [g for g in [p + timedelta(days=s["offset"])] if g.year == gy]
        else:
            ds = []
            for y in (gy - 1, gy, gy + 1):        # a weekday rule may carry a date into the next civil year
                if not _julian_valid(y, s["month"], s["day"]):
                    continue
                g = julian_to_civil(y, s["month"], s["day"])
                if "weekday" in s:
                    k = 0
                    while k < s.get("n", 1):
                        g += timedelta(days=1)
                        k += g.weekday() == s["weekday"]
                if g.year == gy:
                    ds.append(g)
        for g in ds:
            out.append((g, Item(s["key"], s["name"], s["rank"], "saint", s["text"], s.get("note", ""))))
    out = [(g, it) if it.kind != "fast" or it.end else (g, Item(it.key, it.name, it.rank, it.kind, it.text, it.note, g))
           for g, it in out]                  # a one-day fast ends on its own day
    order = {"feast_of_feasts": 0, "great_feast": 1, "great": 2, "great_fast": 2, "major": 3, "fast_day": 3,
             "saint": 4, "commemoration": 5}
    out.sort(key=lambda t: (t[0], order.get(t[1].rank, 9), t[1].key))
    return tuple(out)


def fasts(gy: int) -> list[Item]:
    """The fast periods that start in civil year gy (with .end) and those of the year before (for January)."""
    res = []
    for y in (gy - 1, gy):
        res += [(g, it) for g, it in year(y) if it.kind == "fast" and it.end]
    return res


def day(d: date) -> OrthoDay:
    out = OrthoDay(d, [it for g, it in year(d.year) if g == d])
    for g, it in fasts(d.year):
        if g <= d <= it.end and it.end != g:
            out.fast = it
    return out


def major(d: date) -> list[Item]:
    """Pascha, the Great Feasts, the first day of each fast and the strict fast days: for the Moon page."""
    return [it for it in day(d).items if it.rank in MAJOR_RANKS]


def civil_to_julian(d: date) -> tuple:
    """The Julian calendar date of civil day d, as (year, month, day)."""
    jdn = d.toordinal() + 1721425
    c = jdn + 32082
    dd = (4 * c + 3) // 1461
    e = c - (1461 * dd) // 4
    m = (5 * e + 2) // 153
    day_ = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year_ = dd - 4800 + m // 10
    return (year_, month, day_)


def julian_label(d: date) -> str:
    """'25 Dec' style label of the Julian date of civil day d."""
    _, m, dd = civil_to_julian(d)
    return f"{dd} {date(2001, m, 1):%b}"


def note(item: Item) -> str:
    return item.text + (f" {item.note}" if item.note else "")


ALASKA_KEYS = frozenset({"s_saints_of_alaska", "s_herman_of_alaska", "s_innocent_of_alaska", "s_jacob_netsvetov",
                         "s_juvenaly_alaska", "s_olga_of_kwethluk", "s_peter_aleut", "s_saints_of_north_america",
                         "s_tikhon_of_moscow"})


def slavonic(key: str) -> str:
    """The Church Slavonic name of a feast or fast, or ''."""
    return od.SLAVONIC.get(key, "")


def is_alaskan(key: str) -> bool:
    """A saint of Alaska (or of North America, whose feast the Diocese of Alaska keeps)."""
    return key in ALASKA_KEYS
