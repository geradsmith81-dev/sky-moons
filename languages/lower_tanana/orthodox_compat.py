# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Alaska Orthodox calendar for the Lower Tanana pages, read from the shared calendar (core/orthodox.py).

The Lower Tanana pages were written for an older form of the Orthodox tables. This module gives them the same
names (day(), RANKS, MOON_PAGE, GREAT_FASTS, name(), text() ...) on top of the one Orthodox calendar that every
language now shares, so the feasts, saints and summaries are kept in one place.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from functools import lru_cache

import orthodox as core
import orthodox_data as od

RANKS = {"feast_of_feasts": "Feast of Feasts", "great_feast": "Great Feast (one of the Twelve)",
         "great": "Great Feast", "great_fast": "Great Fast", "fast_day": "Fast day",
         "commemoration": "Commemoration", "major": "Great saint", "saint": "Saint's day"}
# What the Moon page shows: Pascha, the Twelve Great Feasts, the other great feasts and the fast days, and the
# first day of each great fast.
MOON_PAGE = {"feast_of_feasts", "great_feast", "great", "fast_day"}
GREAT_FASTS = {e["key"] for e in od.FIXED + od.MOVABLE if e["rank"] == "great_fast"}

SOURCES = [
    ("The Diocese of Alaska is the only diocese of the Orthodox Church in America that is entirely on the old "
     "(Julian) calendar; St. Nicholas, Juneau, its one New Calendar parish, returned to it in April 2023.",
     "OrthoChristian.com, 2 May 2023 (orthochristian.com/153792.html)"),
    ("Orthodox Christmas is kept on 7 January. Carolers follow a decorated star with the Nativity icon from house "
     "to house for several days ('starring', Slaviq), and the season runs to the Orthodox New Year on 14 January.",
     "Alaska Public Media, 7 January 2016"),
]

_BY_KEY = {e["key"]: e for e in od.FIXED + od.MOVABLE + od.SAINTS}


@dataclass
class Day:
    date: date
    feasts: list = field(default_factory=list)       # (key, rank, kind)
    saints: list = field(default_factory=list)       # (saint key, rank, note)
    fasts: list = field(default_factory=list)        # keys of the fast periods this day falls in
    fast_starts: list = field(default_factory=list)  # fast periods that begin on this day


@lru_cache(maxsize=32)
def _periods(gy: int) -> tuple:
    """(start, end, key) of every fast period that touches civil year gy."""
    out = []
    for y in (gy - 1, gy, gy + 1):
        for g, it in core.year(y):
            if it.kind == "fast":
                out.append((g, it.end or g, it.key))
    return tuple(sorted(set(out)))


def day(d: date) -> Day:
    out = Day(d)
    for it in core.day(d).items:
        if it.kind == "saint":
            out.saints.append((it.key, it.rank, it.note))
        elif not (it.kind == "fast" and it.rank == "great_fast"):
            out.feasts.append((it.key, it.rank, it.kind))
    for start, end, key in _periods(d.year):
        if start <= d <= end:
            out.fasts.append(key)
            if d == start:
                out.fast_starts.append(key)
    return out


def name(key: str) -> str:
    return _BY_KEY.get(key, {}).get("name", key)


def slavonic(key: str) -> str:
    return core.slavonic(key)


def text(key: str) -> str:
    e = _BY_KEY.get(key, {})
    return e.get("text", "") + (f" {e['note']}" if e.get("note") else "")


def is_alaskan(key: str) -> bool:
    return core.is_alaskan(key)


def julian_label(d: date) -> str:
    """The Julian ('old style') date of a civil date, e.g. '25 Dec O.S.'."""
    j = d - timedelta(days=13)          # exact from 1 March 1900 to 28 February 2100
    return f"{j.day} {j:%b} O.S."
