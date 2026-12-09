# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Sky Dołt'ol calendar: Koyukon moons, in a year that begins with the winter-solstice moon.

How a date is placed:

1. Moons. Each moon (month) begins with a new moon at the user's place. Two rules are offered:
   * CRESCENT (default): the first evening on which the young crescent is predicted to be visible (Yallop's
     q test at the "best time", from NASA JPL DE440s). The moon's Day 1 is the next day; days run from
     midnight to midnight. A moon has 29 or 30 days: when no evening up to three days after the new moon passes
     the test, the moon is given 30 days and the next one begins (marked "not sighted" in the app). A sighting
     is never accepted before the 29th day.
   * DARK: Day 1 is the day after the local date of the astronomical new moon (conjunction).
2. Years. Jetté (KAD p. 739) gives sixteen Koyukon month names: twelve regular months and four embolismal
   months, "one for each season of the year", any one of which "may be inserted when necessary"; its place "must be such as to preserve their
   significance to the names of the other months" (KAD p. 739).
   The first month, Benenh Nots'eghededeyhdlee, holds the winter solstice: hʉyh kk'aatl'ot 'winter solstice,
   the new year' (KAD p. 276). So the app's year begins with the moon in which the local date of the
   December solstice falls, and runs to the day before the next one. When thirteen moons lie between one
   solstice moon and the next, the year is a leap year and one embolismal month is added. Jetté does not say
   how the need was judged, so the app uses a rule of its own (CHECKS below): in a year of thirteen moons it
   reads the months through in Jetté's order, and at each embolismal slot it asks whether the moon that would
   take the next regular month's name ends too early for that month (Telel Zo'ʉ before about 22 January, the
   canoe month before about 24 April, Nołdlaagh Noghe' before about 23 August). The first slot where the months
   are found running ahead of the sun gets the extra month; if none does, the winter one (m16) ends the year.
   Each of the four is used in about a quarter of leap years. This is the app's rule, not a documented
   Koyukon one.
   The year is labelled by the Gregorian years it spans ("2026-27": December 2026 to November or December 2027).
3. Days of the week are numbered Day 1 (Sunday) to Day 7 (Saturday) in Sky Moons. The Koyukon names are Jetté's, all attested
   in the dictionary (KAD pp. 164, 287).
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo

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
    "solstice": "Solstice: the first moon always holds the December solstice; in a year of thirteen moons the "
                "embolismal month that best fits the seasons is added (Jetté's four, one for each season)",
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
    year: int                 # year label (the Gregorian year after the December solstice that begins it)
    pos: int                  # 1..12 or 1..13 within the year
    key: str                  # ky_words key (m01 .. m16)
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
        return self.key in tw.EMBOLISMAL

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
    """Index (into lun) of the first moon of the year labelled `year`: the moon that holds the December
    solstice of year-1."""
    sol = _solstice_date(year - 1, ZoneInfo(rules.tz))
    for i in range(len(lun) - 1):
        if lun[i].day1 <= sol < lun[i + 1].day1:
            return i
    raise ValueError(f"no solstice moon for {year}")


def anchor_key(rules: Rules) -> str:
    return tw.SOLSTICE_KEY


# When the months run ahead of the sun. Jetté gives no rule for choosing among his four embolismal months
# ("Any of these may be inserted when necessary"), so the app uses this one. At each embolismal slot it
# looks at the moon that would take the next regular month's name. If that moon would end before the day given
# here (days after the winter solstice that opened the year), the months are running ahead and the embolismal
# month is put in first. This is only asked in a year of thirteen moons, and only one is added. The days are
# spaced so that the earlier the year began, the sooner the drift is noticed (each of the four is used in
# about a quarter of leap years), and they agree with Jetté's notes on the months that follow:
#   m03 Telel Zo'ʉ must run to about 22 January ("about late January through February", KAD p. 671);
#   m07 Benenh Tots'eeyhleyaayee to about 24 April (the canoe month, after the ice goes out in May, KAD p. 658);
#   m12 Nołdlaagh Noghe' to about 23 August ("It begins in our August, and ends in September", KAD p. 381);
#   m01 must hold the winter solstice (KAD p. 470), which is Jetté's own rule.
CHECKS = {"m02": ("m03", 32), "m06": ("m07", 124), "m11": ("m12", 245), "m16": ("m01", None)}


def not_before(emb: str, sol: date, sol_next: date) -> date:
    """The earliest last day for the regular month that follows the embolismal slot `emb`, in the year that
    begins at the solstice `sol` and ends before the solstice `sol_next`."""
    nxt, days = CHECKS[emb]
    return sol_next if days is None else sol + timedelta(days=days)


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

    def embolismal(self, y: int) -> str | None:
        for m in self.year(y):
            if m.is_leap_moon:
                return m.key
        return None

    @property
    def first_day(self) -> date:
        return self.moons[0].start

    @property
    def last_day(self) -> date:
        return self.moons[-1].end


def build(rules: Rules, y0: int, y1: int) -> Block:
    """Moons of the years y0..y1 (year labels, see the module notes).

    Every year begins with the moon that holds the December solstice, so a year has thirteen moons when
    thirteen lie between one solstice moon and the next. In such a year the months are read through in
    Jetté's order; at each embolismal slot the app looks at the moon that would take the next regular month's
    name, and if it would end before that month's earliest day (CHECKS) the embolismal month goes in there.
    If no check fails first, the winter embolismal month m16 goes in at the end of the year."""
    y0, y1 = max(y0, FIRST_YEAR), min(y1, LAST_YEAR)
    tz = ZoneInfo(rules.tz)
    lun = lunations(rules, date(y0 - 2, 6, 1), date(y1 + 1, 12, 31))
    anchors = {y: _anchor(lun, y, rules) for y in range(y0, y1 + 2)}
    moons = []
    for y in range(y0, y1 + 1):
        idx = list(range(anchors[y], anchors[y + 1]))
        if len(idx) not in (12, 13):
            raise ValueError(f"{len(idx)} moons between the solstice moons of {y - 1} and {y}")
        leap = len(idx) == 13
        emb = None
        if leap:
            sol, sol_next = _solstice_date(y - 1, tz), _solstice_date(y, tz)
            pos = 0
            for k in tw.LEAP_ORDER:
                if k in tw.EMBOLISMAL:
                    end = lun[idx[pos] + 1].day1 - timedelta(days=1)
                    if end < not_before(k, sol, sol_next) or k == tw.EMBOLISMAL[-1]:
                        emb = k
                        break
                    continue
                pos += 1
        for pos, (i, k) in enumerate(zip(idx, tw.order_with(emb)), start=1):
            a, b = lun[i], lun[i + 1]
            moons.append(Moon(y, pos, k, a.day1, b.day1 - timedelta(days=1), leap, a.conj_utc, a.conj_date,
                              a.seen, a.zone, b.conj_date))
    return Block(rules, y0, y1, moons)


def year_of(d: date) -> int:
    """The year label of a date, roughly (the year begins with the solstice moon, between late November and
    late December; near the turn of the year look the date up in a Block instead)."""
    return d.year + 1 if (d.month == 12 and d.day >= 22) else d.year


def label(y: int) -> str:
    """'2026-27': the Gregorian years a moon-year spans."""
    return f"{y - 1}–{y % 100:02d}"


def weekday(d: date) -> dict:
    """Day 1 (Sunday) .. Day 7 (Saturday) with its Koyukon name."""
    return tw.WEEKDAYS[d.isoweekday() % 7]
