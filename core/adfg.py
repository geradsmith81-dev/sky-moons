# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Alaska hunting, trapping, fishing and bird seasons for the Tanana Valley (data/adfg_seasons.csv).

One table serves every language. It covers Units 20A, 20B, 20C and 20F and the Tanana River fisheries. Each
language offers its own area groups, default group and note on the units that are not compiled (ADFG in
languages/<language>/pack.py); select() and in_group() take that language's groups. See docs/ADFG_SOURCES.md.

The table (174 rows) was compiled on 8 December 2026, mainly from the official text of the Alaska Administrative
Code, Title 5 (the regulations the ADF&G booklets summarize), 50 CFR 92 (spring and summer migratory-bird
subsistence harvest) and ADF&G and federal announcements of 2026. The ADF&G booklets themselves could not be
downloaded for the compilation; rows that rest on secondary sightings of them say so in their notes. Details,
open questions and emergency orders: docs/ADFG_SOURCES.md. Seasons change by emergency order, sometimes at a
day's notice, and the regulations govern.

The open and close columns keep the regulation's own words: month-day ("09-01"), two periods ("09-01; 11-21"),
"last day of Feb", "year-round", "no open season", "by emergency order", or a dated 2026 action. spans() turns the
month-day forms into dates for the regulatory year 1 July 2026 - 30 June 2027 (calendar 2026 for the sport-fishing
rows); everything else is listed but never shown as opening or closing on a given day.
"""
from __future__ import annotations

import csv
import os
import re
from dataclasses import dataclass, field
from datetime import date, timedelta
from functools import lru_cache

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the program folder (this file is in core/)
FILE = os.path.join(HERE, "data", "adfg_seasons.csv")
COMPILED = date(2026, 12, 8)
REG_YEAR = (date(2026, 7, 1), date(2027, 6, 30))

CATEGORIES = {"hunting": "Hunting", "trapping": "Trapping", "birds": "Birds (waterfowl, cranes, subsistence birds)",
              "fishing-subsistence": "Subsistence fishing", "fishing-personal-use": "Personal-use fishing",
              "fishing-sport": "Sport fishing"}
# Area groups for the settings. A row belongs to a group when its area names one of the words; rows for the
# whole of Unit 20, the Northern zone or the state belong to every group. These are the groups of the Tanana Valley
# table; a language may offer others (its pack's ADFG["groups"]).
FAIRBANKS_20B = ["20B", "Fairbanks", "Minto", "Creamer", "Chena", "Salcha"]
NENANA_20A = ["20A"]
KANTISHNA_20C = ["20C", "Kantishna", "Toklat"]
MANLEY_20F = ["20F", "Manley"]
TANANA_FISHERIES = ["Tanana", "District 6", "Subdistrict", "6-A", "6-B", "6-C", "Chatanika", "Tolovana", "Piledriver",
                    "Moose Creek", "Nenana"]
AREA_GROUPS = {
    "20A (Nenana-Wood River-Delta)": NENANA_20A,
    "20B (Fairbanks, Minto Flats, Chena, Salcha)": FAIRBANKS_20B,
    "20C (Kantishna-Toklat)": KANTISHNA_20C,
    "20F (Manley-Tanana-Yukon)": MANLEY_20F,
    "Tanana River fisheries (District 6)": TANANA_FISHERIES,
}
_WIDE = ("Unit 20 (", "Unit 20", "Units ", "Northern zone", "statewide", "Interior region", "Remainder of Unit 20")

CAVEAT = ("Check before you go. This table was compiled on 8 December 2026 from the Alaska Administrative Code and "
          "ADF&G and federal announcements; the ADF&G booklets could not be read for it, and some rows are marked "
          "not confirmed. Seasons change by emergency order. The regulations and current emergency orders "
          "(www.adfg.alaska.gov) govern.")


def _md(t: str, y: int) -> date | None:
    t = t.strip()
    if t.lower() == "last day of feb":
        return date(y, 3, 1) - timedelta(days=1)
    m = re.fullmatch(r"(\d{2})-(\d{2})", t)
    return date(y, int(m.group(1)), int(m.group(2))) if m else None


def _year_for(month: int, calendar_year: bool) -> int:
    if calendar_year:
        return 2026
    return 2026 if month >= 7 else 2027


@dataclass(frozen=True)
class Row:
    category: str
    species: str
    area: str
    residency: str
    hunt_type: str
    open: str
    close: str
    limit: str
    notes: str
    reg_year: str
    source_title: str
    source_url: str
    source_page: str
    spans: tuple = field(default=(), compare=False)

    @property
    def year_round(self) -> bool:
        t = (self.open + " " + self.close).lower()
        return ("year-round" in t or "no closed season" in t) and not self.spans

    @property
    def closed(self) -> bool:
        t = self.open.lower()
        return t.startswith("no open season") or t == "closed"

    @property
    def expired(self) -> bool:
        t = (self.reg_year + " " + self.open + " " + self.close).lower()
        return "expired" in t or "season ended" in t or "superseded" in t

    def unconfirmed(self) -> bool:
        return "not confirmed" in (self.notes + self.open + self.close).lower()

    def is_open(self, d: date) -> bool:
        return any(a <= d <= b for a, b in self.spans)

    def overlaps(self, a: date, b: date) -> bool:
        return any(x <= b and y >= a for x, y in self.spans)

    def opens(self, d: date) -> bool:
        """True when a season really opens on d (not where a period was cut at the regulatory year's start)."""
        if d.month == 7 and d.day == 1 and "07-01" not in self.open:
            return False
        if d.month == 1 and d.day == 1 and "01-01" not in self.open:
            return False
        return any(a == d for a, _ in self.spans)

    def closes(self, d: date) -> bool:
        if d.month == 6 and d.day == 30 and "06-30" not in self.close:
            return False
        if d.month == 12 and d.day == 31 and "12-31" not in self.close:
            return False
        return any(b == d for _, b in self.spans)

    def dates_text(self) -> str:
        if self.spans:
            return "; ".join(f"{a:%d %b %Y} to {b:%d %b %Y}" for a, b in self.spans)
        return f"{self.open} to {self.close}" if self.open != self.close else self.open


def spans(open_t: str, close_t: str, reg_year: str) -> tuple:
    """Dated (open, close) pairs for the month-day forms, else ()."""
    if reg_year.startswith("2026-27"):
        cal = False
    elif reg_year.startswith("2026 (calendar"):
        cal = True
    else:
        return ()
    o = [s.strip() for s in open_t.split(";")]
    c = [s.strip() for s in close_t.split(";")]
    if len(o) != len(c):
        return ()
    out = []
    for a, b in zip(o, c):
        ma = re.fullmatch(r"(\d{2})-\d{2}", a)
        if not ma:
            return ()
        da = _md(a, _year_for(int(ma.group(1)), cal))
        mb = re.fullmatch(r"(\d{2})-\d{2}", b)
        yb = _year_for(int(mb.group(1)), cal) if mb else (2027 if not cal else 2026)
        db = _md(b, yb)
        if da is None or db is None:
            return ()
        if db < da:
            db = _md(b, yb + 1)
        lo, hi = (date(2026, 1, 1), date(2026, 12, 31)) if cal else REG_YEAR
        # a period that runs across 1 July (e.g. 15 Apr - 1 Oct) falls partly in each regulatory year: keep the
        # parts that lie inside this one
        for shift in (-1, 0):
            x = _shift(da, shift)
            y = _shift(db, shift)
            if x <= hi and y >= lo:
                out.append((max(x, lo), min(y, hi)))
    return tuple(sorted(set(out)))


def _shift(d: date, years: int) -> date:
    try:
        return d.replace(year=d.year + years)
    except ValueError:                       # 29 February
        return d.replace(year=d.year + years, day=28)


@lru_cache(maxsize=1)
def rows() -> tuple:
    if not os.path.exists(FILE):
        return ()
    out = []
    with open(FILE, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            vals = {k: (r.get(k) or "").strip() for k in Row.__dataclass_fields__ if k != "spans"}
            out.append(Row(**vals, spans=spans(vals["open"], vals["close"], vals["reg_year"])))
    return tuple(out)


def categories() -> list[str]:
    seen = []
    for r in rows():
        if r.category not in seen:
            seen.append(r.category)
    return seen


def in_group(r: Row, groups, area_groups: dict | None = None) -> bool:
    """True when row r belongs to one of the chosen groups. area_groups maps each group to its words (the
    language's own groups; the Tanana Valley groups above if not given)."""
    area_groups = area_groups or AREA_GROUPS
    if not groups:
        return True
    if any(r.area.startswith(w) or w in r.area for w in _WIDE) and not any(
            k in r.area for g in area_groups.values() for k in g if k not in ("Tanana",)):
        return True
    return any(w in r.area for g in groups for w in area_groups.get(g, [g]))


def select(cats=None, groups=None, residency=None, area_groups: dict | None = None) -> list[Row]:
    """Rows of the chosen categories and area groups, for residents ("resident") or nonresidents."""
    out = []
    for r in rows():
        if cats and r.category not in cats:
            continue
        if not in_group(r, groups, area_groups):
            continue
        res = r.residency.lower()
        if residency == "resident" and res == "nonresident":
            continue
        if residency == "nonresident" and "resident" in res and "nonresident" not in res:
            continue
        if residency == "nonresident" and "subsistence" in res:
            continue
        out.append(r)
    return out


def open_on(d: date, sel: list[Row]) -> list[Row]:
    return [r for r in sel if r.is_open(d) and not r.expired]


def in_span(a: date, b: date, sel: list[Row]) -> list[Row]:
    return [r for r in sel if r.overlaps(a, b) and not r.expired]


def year_round(sel: list[Row]) -> list[Row]:
    return [r for r in sel if r.year_round and not r.expired]


def covers(d: date) -> bool:
    return date(2026, 1, 1) <= d <= REG_YEAR[1]
