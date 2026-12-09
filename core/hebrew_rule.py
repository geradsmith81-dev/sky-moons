# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Hebrew calendar's leap-month rule, used to decide which years get the eagles-return moon.

Two forms of the rule are offered:

* CYCLE (default): the fixed rabbinic calendar's 19-year cycle. A Hebrew year AM y is a leap year when
  (7y + 1) mod 19 < 7, that is in years 3, 6, 8, 11, 14, 17 and 19 of each cycle. 1 Nisan of each year is
  found with the standard arithmetic of the fixed calendar (the molad of Tishrei and the four postponement
  rules, Maimonides, Laws of the Sanctification of the Moon, chapters 6-8), written here from that description.
* SPRING: the older rule behind the cycle (Maimonides 4:2). The year gets a leap month when the spring
  equinox would otherwise fall after the 15th day of the Nisan moon.

Dates are Python ``date`` objects; Python's ordinal numbering is the same proleptic Gregorian day count
(1 = 1 January of year 1) that calendar arithmetic calls R.D. (Rata Die).
"""
from __future__ import annotations

from datetime import date, timedelta

PARTS_PER_DAY = 25920                 # 24 hours x 1080 parts
HEBREW_EPOCH = -1373427               # day number of 1 Tishrei AM 1 (7 October 3761 BCE, Julian calendar)
NISAN_TO_ELUL = 30 + 29 + 30 + 29 + 30 + 29   # 177 days from 1 Nisan to the next 1 Tishrei

CYCLE_LEAP_YEARS = (3, 6, 8, 11, 14, 17, 19)


def is_leap(am_year: int) -> bool:
    """True for a Hebrew leap year (13 months)."""
    return (7 * am_year + 1) % 19 < 7


def cycle_position(am_year: int) -> int:
    """Year of the 19-year cycle, 1..19."""
    return (am_year - 1) % 19 + 1


def months_before(am_year: int) -> int:
    """Lunar months from the epoch to Tishrei of am_year."""
    return (235 * am_year - 234) // 19


def elapsed_days(am_year: int) -> int:
    """Days from the epoch's Tishrei to Tishrei of am_year, with the 'molad zaken' and 'lo ADU' postponements."""
    m = months_before(am_year)
    parts = 12084 + 13753 * m          # parts after the epoch molad, counted from noon (the molad zaken rule)
    days = 29 * m + parts // PARTS_PER_DAY
    if (3 * (days + 1)) % 7 < 3:       # Rosh Hashanah may not fall on Sunday, Wednesday or Friday
        days += 1
    return days


def year_delay(am_year: int) -> int:
    """The two remaining postponements (GaTaRaD, BeTU'TaKPaT), expressed through the year lengths."""
    ny0, ny1, ny2 = elapsed_days(am_year - 1), elapsed_days(am_year), elapsed_days(am_year + 1)
    if ny2 - ny1 == 356:
        return 2
    if ny1 - ny0 == 382:
        return 1
    return 0


def new_year(am_year: int) -> date:
    """1 Tishrei of am_year (Gregorian)."""
    return date.fromordinal(HEBREW_EPOCH + elapsed_days(am_year) + year_delay(am_year))


def nisan_1(am_year: int) -> date:
    """1 Nisan of am_year: 177 days before 1 Tishrei of the next year."""
    return new_year(am_year + 1) - timedelta(days=NISAN_TO_ELUL)


def am_of_spring(greg_year: int) -> int:
    """The Hebrew year whose Nisan falls in the spring of greg_year."""
    return greg_year + 3760
