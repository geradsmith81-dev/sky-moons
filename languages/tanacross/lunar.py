# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Sky Gheldzeey calendar: Tanacross moons, in a year that begins with the bull-moose moon in the fall.

How a date is placed:

1. Moons. Each moon (month) begins with a new moon at the user's place. Two rules are offered:
   * CRESCENT (default): the first evening on which the young crescent is predicted to be visible (Yallop's
     q test at the "best time", from NASA JPL DE440s). The moon's Day 1 is the next day; days run from
     midnight to midnight. A moon has 29 or 30 days: in the far north the young Moon often sets before the Sun
     on late-summer and autumn evenings, and when no evening up to three days after the new moon passes the
     test, the moon is given 30 days and the next one begins (marked "not sighted" in the app). A sighting is
     never accepted before the 29th day.
   * DARK: Day 1 is the day after the local date of the astronomical new moon (conjunction).
2. Years. The year begins in the fall with wunenh ch'et'ą̆ą' dit-tsiig, the September moon of the Tanacross Learners'
   Dictionary, as the Middle Tanana (Salcha) year began in September and McKennan's Upper Tanana year with the moose-rutting moon. It has twelve moons, or
   thirteen when the thirteenth moon, wunenh ch'et'ą̆ą' delt'eł 'month when the leaves are red' (derived) (after McKennan's thirteenth
   Upper Tanana moon), is added at the end of the year. Which years have thirteen moons is set by an anchor moon
   in every year, chosen by the leap rule:
   * SOLSTICE (default): the anchor is wunenh nach'ehjedh (December): the moon in which the local date of the
     December solstice falls. When thirteen moons lie between one year's December moon and the next, the year that holds
     the earlier one ends with the thirteenth moon.
   * CYCLE: the anchor is the March moon, Ch'es̲h̲ăan' S̲ăa' 'eagle month', placed as Sky Dodetili places its Nisan moon: the moon
     whose Day 1 is closest to 1 Nisan of the fixed Hebrew calendar.
   * SPRING: the anchor is the first moon whose 15th day falls on or after the local date of the March equinox.
   The year is labelled by the Gregorian years it spans ("2026-27": September 2026 to August 2027).
3. Days of the week are numbered Day 1 (Sunday) to Day 7 (Saturday) in Sky Moons, as in Sky Dodetili. The Tanacross names are
   derived from the Lower Tanana pattern, in which Tuesday to Friday are 'second day' to 'fifth day'.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo

import hebrew_rule as hr
from . import words as tw
import sky_engine as se

FIRST_YEAR, LAST_YEAR = 1900, 2100

START_RULES = {
    "crescent": "First crescent: the moon begins the day after the young crescent is first predicted visible",
    "dark": "Dark moon: the moon begins the day after the astronomical new moon",
}
CRITERIA = {
    "naked": "Naked eye (Yallop zones A and B)",
    "aided": "Naked eye or binoculars (Yallop zones A to C)",
}
CRIT_ZONES = {"naked": ("A", "B"), "aided": ("A", "B", "C")}
LEAP_RULES = {
    "solstice": "Solstice: the December moon always holds the December solstice (the thirteenth moon ends the year when needed)",
    "cycle": "Hebrew 19-year cycle (the March moon placed as Sky Dodetili places Nisan)",
    "spring": "Hebrew spring rule (the March moon's 15th day falls on or after the equinox)",
}
NOT_SEEN_DAYS = 4          # CRESCENT rule: Day 1 at the latest this many days after the new moon's local date


@dataclass(frozen=True)
class Lunation:
    conj_utc: datetime
    conj_date: date           # local date of the new moon
    day1: date
    seen: date | None         # evening of the predicted first sighting (CRESCENT rule)
    zone: str                 # Yallop zone of that evening ("" if not sighted or DARK rule)


@dataclass(frozen=True)
class Moon:
    year: int                 # year label (the Gregorian year in which the year ends, in August)
    pos: int                  # 1..12 or 1..13 within the year
    key: str                  # tc_words key
    start: date
    end: date                 # last day (inclusive)
    leap_year: bool
    conj_utc: datetime
    conj_date: date
    seen: date | None
    zone: str
    next_conj_date: date      # local date of the following new moon

    @property
    def length(self) -> int:
        return (self.end - self.start).days + 1

    @property
    def info(self) -> dict:
        return tw.moon(self.key)

    @property
    def is_leap_moon(self) -> bool:
        return self.key == "leap"

    def day(self, d: date) -> int:
        return (d - self.start).days + 1

    def dark_days(self) -> list[date]:
        """Days at the end of this moon when no moon is seen: from the day before the next new moon."""
        first = self.next_conj_date - timedelta(days=1)
        return [d for d in (first + timedelta(days=i) for i in range((self.end - first).days + 1))
                if self.start <= d <= self.end]


@dataclass(frozen=True)
class Rules:
    lat: float
    lon: float
    tz: str
    start: str = "crescent"
    crit: str = "naked"
    leap: str = "solstice"

    def place(self) -> dict:
        return {"lat": self.lat, "lon": self.lon, "tz": self.tz}


# ------------------------------------------------------------------------------------------- lunations
def lunations(rules: Rules, d0: date, d1: date) -> list[Lunation]:
    """Every new moon between d0 and d1 with the Day 1 of the moon it begins."""
    tz = ZoneInfo(rules.tz)
    conj = se.new_moons(d0, d1)
    if rules.start == "dark":
        out = []
        for c in conj:
            cd = c.astimezone(tz).date()
            out.append(Lunation(c, cd, cd + timedelta(days=1), None, ""))
        return out
    table = se.crescent_table(d0, d1, rules.place(), days_before=0, days_after=NOT_SEEN_DAYS)
    ok = CRIT_ZONES[rules.crit]
    rows = list(table.itertuples(index=False)) if len(table) else []
    out = []
    for c in conj:
        cd = c.astimezone(tz).date()
        seen, zone = None, ""
        # the table finds its own new moons over a different interval, so the times differ by fractions of a
        # second: match them by time, not by equality
        mine = [r for r in rows if abs((r.conj_utc.to_pydatetime() - c).total_seconds()) < 3600]
        for row in sorted(mine, key=lambda r: r.evening):
            if row.evening < cd or row.evening > cd + timedelta(days=NOT_SEEN_DAYS - 1):
                continue
            if row.yallop in ok:
                seen, zone = row.evening, row.yallop
                break
        out.append(Lunation(c, cd, seen + timedelta(days=1) if seen else None, seen, zone))
    # A moon has 29 or 30 days, as in every sighted lunar calendar: if the crescent is not predicted by the
    # 30th day, the next moon begins anyway, and a sighting is never accepted before the 29th day.
    fixed = []
    for i, x in enumerate(out):
        if i == 0:
            day1 = x.day1 or x.conj_date + timedelta(days=2)
        else:
            prev = fixed[-1].day1
            lo, hi = prev + timedelta(days=29), prev + timedelta(days=30)
            if x.day1 is None:     # not sighted: 30 days, but never later than the 3rd day after the new moon
                day1 = max(lo, min(hi, x.conj_date + timedelta(days=NOT_SEEN_DAYS - 1)))
            else:
                day1 = min(max(x.day1, lo), hi)
        day1 = max(day1, x.conj_date + timedelta(days=1))
        seen = x.seen if (x.day1 is not None and day1 == x.day1) else None
        fixed.append(Lunation(x.conj_utc, x.conj_date, day1, seen, x.zone if seen else ""))
    return fixed


def _equinox_date(year: int, tz) -> date:
    for t, k in se.seasons(date(year, 3, 1), date(year, 4, 1)):
        if k == 0:
            return t.astimezone(tz).date()
    raise ValueError(f"no March equinox found in {year}")


def _solstice_date(year: int, tz) -> date:
    for t, k in se.seasons(date(year, 12, 1), date(year + 1, 1, 1)):
        if k == 3:
            return t.astimezone(tz).date()
    raise ValueError(f"no December solstice found in {year}")


def _anchor(lun: list[Lunation], year: int, rules: Rules) -> int:
    """Index (into lun) of the anchor moon of the year labelled `year` (September year-1 to August year).

    SOLSTICE: the moon holding the December solstice of year-1. CYCLE and SPRING: the March moon of `year`."""
    if rules.leap == "solstice":
        sol = _solstice_date(year - 1, ZoneInfo(rules.tz))
        for i in range(len(lun) - 1):
            if lun[i].day1 <= sol < lun[i + 1].day1:
                return i
        raise ValueError(f"no solstice moon for {year}")
    if rules.leap == "spring":
        eq = _equinox_date(year, ZoneInfo(rules.tz))
        for i, x in enumerate(lun):
            if x.day1 + timedelta(days=14) >= eq:
                return i
        raise ValueError(f"no spring moon for {year}")
    target = hr.nisan_1(hr.am_of_spring(year))
    return min(range(len(lun)), key=lambda i: abs((lun[i].day1 - target).days))


def anchor_key(rules: Rules) -> str:
    return tw.SOLSTICE_KEY if rules.leap == "solstice" else tw.SPRING_KEY


@dataclass
class Block:
    """All moons of the years y0..y1 for one set of rules."""
    rules: Rules
    y0: int
    y1: int
    moons: list

    def years(self) -> list[int]:
        return list(range(self.y0, self.y1 + 1))

    def year(self, y: int) -> list[Moon]:
        return [m for m in self.moons if m.year == y]

    def moon_at(self, d: date) -> Moon | None:
        for m in self.moons:
            if m.start <= d <= m.end:
                return m
        return None

    @property
    def first_day(self) -> date:
        return self.moons[0].start

    @property
    def last_day(self) -> date:
        return self.moons[-1].end


def build(rules: Rules, y0: int, y1: int) -> Block:
    """Moons of the years y0..y1 (year labels, see the module notes)."""
    y0, y1 = max(y0, FIRST_YEAR), min(y1, LAST_YEAR)
    lun = lunations(rules, date(y0 - 2, 6, 1), date(y1 + 2, 7, 1))
    anchors = {y: _anchor(lun, y, rules) for y in range(y0 - 1, y1 + 3)}
    leap = {}
    for y in range(y0, y1 + 3):
        gap = anchors[y] - anchors[y - 1]
        if gap not in (12, 13):
            raise ValueError(f"{gap} moons between the anchor moons of {y - 1} and {y}")
        leap[y] = gap == 13
    before = tw.COMMON_ORDER.index(anchor_key(rules))     # moons before the anchor in a common year
    if tw.LEAP_AFTER > before:
        # The thirteenth moon comes after the anchor (at the end of the year): a year has thirteen moons when
        # thirteen moons lie between its anchor and the next year's.
        leap = {y: leap[y + 1] for y in range(y0, y1 + 1)}
        first = {y: anchors[y] - before for y in range(y0, y1 + 2)}
    else:
        first = {y: anchors[y] - before - (1 if leap[y] else 0) for y in range(y0, y1 + 2)}
    moons = []
    for y in range(y0, y1 + 1):
        keys = tw.order(leap[y])
        idx = list(range(first[y], first[y + 1]))
        if len(idx) != len(keys):
            raise ValueError(f"year {y}: {len(idx)} moons for {len(keys)} names")
        for pos, (i, k) in enumerate(zip(idx, keys), start=1):
            a, b = lun[i], lun[i + 1]
            moons.append(Moon(y, pos, k, a.day1, b.day1 - timedelta(days=1), leap[y], a.conj_utc, a.conj_date,
                              a.seen, a.zone, b.conj_date))
    return Block(rules, y0, y1, moons)


def year_of(d: date) -> int:
    """The year label of a date (the year that holds it begins in late August or September)."""
    return d.year + 1 if d.month >= 9 else d.year


def label(y: int) -> str:
    """'2026-27': the Gregorian years a moon-year spans."""
    return f"{y - 1}–{y % 100:02d}"


def weekday(d: date) -> dict:
    """Day 1 (Sunday) .. Day 7 (Saturday) with its Tanacross name."""
    return tw.WEEKDAYS[d.isoweekday() % 7]


def cycle_year(y: int) -> int:
    """Year of the Hebrew 19-year cycle for the year label y (the spring of year y)."""
    return hr.cycle_position(hr.am_of_spring(y))
