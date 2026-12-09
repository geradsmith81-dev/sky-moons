# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Roman Catholic year (Latin Church, Roman Rite) on civil dates, as kept in Koyukon country.

Feasts, seasons, names and summaries come from Sky Paschalion (catholic_data.py). Sky Paschalion gives the dates of
the universal calendar but does not move a feast that is impeded; this module adds the transfers of the General
Norms for the Liturgical Year and the Calendar (1969, with the Congregation for Divine Worship's notes of 2008):

* the Annunciation, when 25 March falls in Holy Week or the Easter octave, moves to the Monday after the Second
  Sunday of Easter; on a Sunday of Lent, to the Monday;
* St. Joseph, when 19 March falls in Holy Week, moves to the Saturday before Palm Sunday; on a Sunday of Lent, to
  the Monday;
* the Immaculate Conception, on the Second Sunday of Advent, moves to the Monday;
* the Nativity of St. John the Baptist, when 24 June is the day of the Sacred Heart, moves to 23 June (as in 2022).

With US = True (the default) the app follows the dioceses of the United States, Fairbanks among them: Epiphany on
the Sunday between 2 and 8 January (the Baptism of the Lord on the Monday after, when Epiphany is 7 or 8 January),
the Ascension on the Seventh Sunday of Easter (every US province but Boston, Hartford, New York, Newark,
Philadelphia and Omaha), Corpus Christi on the Sunday after Trinity Sunday, and Our Lady of Guadalupe (12 Dec) as a
feast. Holy days of obligation follow canon 1246 and, for the US, the USCCB's 1991 decree (1 Jan, 15 Aug and 1 Nov
are not of obligation when they fall on a Saturday or a Monday).

Saints' days (memorials) are shown on their dates; on a Sunday, a solemnity, in Holy Week or the Easter octave,
or on Ash Wednesday they are not kept, and in Lent they are only commemorated, as the notes say.

day(d) -> CathDay with the feasts and saints of a civil date, its season, liturgical color and Sunday name.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from functools import lru_cache

import catholic_data as cd
from episcopal import advent_sunday, easter

US = True     # set by the app (Settings): follow the calendar of the dioceses of the United States

CREDIT = ("Feasts, saints and summaries from Sky Paschalion (Latin Church, Roman Rite); transfers from the General "
          "Norms for the Liturgical Year and the Calendar and the USCCB; Our Lady of the Snows at Nulato from "
          "Loyens 1966.")
RANK_LABEL = {"feast_of_feasts": "Solemnity of solemnities", "solemnity": "Solemnity", "triduum": "Paschal Triduum",
              "feast": "Feast", "memorial": "Memorial", "major": "Feast", "saint": "Memorial",
              "fast_day": "Day of fasting", "season": "Season", "commemoration": "Commemoration",
              "patronal": "Patronal feast (Nulato)", "us_feast": "Feast (United States)"}
MAJOR_RANKS = ("feast_of_feasts", "solemnity", "triduum", "fast_day", "patronal")
COLOURS = {"white": "#f7f3e8", "violet": "#6b3f8f", "red": "#b3262d", "green": "#2f7a3d", "rose": "#d17b9a",
           "black": "#1d1d1d"}
RED = {"palm_sunday", "good_friday", "pentecost", "peter_paul", "exaltation_cross"}
SEASON_NAMES = {"advent": "Advent", "christmas": "Christmas", "ordinary": "Ordinary Time", "lent": "Lent",
                "triduum": "Paschal Triduum", "easter": "Easter"}


@dataclass
class Item:
    key: str
    name: str
    rank: str
    kind: str                 # feast, fast, commemoration, saint, season
    text: str
    note: str = ""
    kept: bool = True         # False: a saint's day that gives way (Sunday, solemnity, Holy Week ...)
    obligation: bool = False


@dataclass
class CathDay:
    d: date
    items: list = field(default_factory=list)
    season: str = ""
    colour: str = "green"
    sunday: str = ""

    def title(self) -> str:
        for it in self.items:
            if it.kept and it.kind != "saint":
                return it.name
        return self.sunday

    @property
    def season_label(self) -> str:
        return SEASON_NAMES.get(self.season, "")


def _sunday_on_or_after(d: date) -> date:
    return d + timedelta(days=(6 - d.weekday()) % 7)


def _ordinal(n: int) -> str:
    words = {1: "First", 2: "Second", 3: "Third", 4: "Fourth", 5: "Fifth", 6: "Sixth", 7: "Seventh"}
    if n in words:
        return words[n]
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


@lru_cache(maxsize=None)
def anchors(y: int, us: bool) -> dict:
    """The movable dates of the church year that has its Easter in civil year y."""
    e = easter(y)
    if us:
        epiph = _sunday_on_or_after(date(y, 1, 2))
        baptism = epiph + timedelta(days=1) if epiph.day >= 7 else epiph + timedelta(days=7)
    else:
        epiph = date(y, 1, 6)
        baptism = epiph + timedelta(days=7 - epiph.weekday() - 1 if epiph.weekday() != 6 else 7)
    xmas = date(y, 12, 25)
    hf = _sunday_on_or_after(date(y, 12, 26))
    holy_family = hf if hf.year == y and hf.day <= 31 and hf != date(y, 1, 1) else date(y, 12, 30)
    if xmas.weekday() == 6:
        holy_family = date(y, 12, 30)
    adv = advent_sunday(y)
    return {
        "easter": e, "epiphany": epiph, "baptism_of_the_lord": baptism, "ash_wednesday": e - timedelta(days=46),
        "palm_sunday": e - timedelta(days=7), "holy_thursday": e - timedelta(days=3),
        "good_friday": e - timedelta(days=2), "holy_saturday": e - timedelta(days=1),
        "divine_mercy": e + timedelta(days=7),
        "ascension": e + timedelta(days=42 if us else 39), "pentecost": e + timedelta(days=49),
        "trinity_sunday": e + timedelta(days=56), "corpus_christi": e + timedelta(days=63 if us else 60),
        "sacred_heart": e + timedelta(days=68), "immaculate_heart": e + timedelta(days=69),
        "advent_1": adv, "christ_the_king": adv - timedelta(days=7), "holy_family": holy_family,
    }


FIXED = {"mary_mother_of_god": (1, 1), "presentation_of_the_lord": (2, 2), "joseph": (3, 19),
         "annunciation": (3, 25), "nativity_john_baptist": (6, 24), "peter_paul": (6, 29),
         "transfiguration": (8, 6), "assumption": (8, 15), "nativity_theotokos": (9, 8),
         "exaltation_cross": (9, 14), "all_saints": (11, 1), "all_souls": (11, 2),
         "immaculate_conception": (12, 8), "nativity": (12, 25)}


def _obligation(key: str, d: date, us: bool) -> bool:
    if key == "pascha":
        return False          # every Sunday is of obligation anyway
    if not us:
        return key in {"nativity", "epiphany", "ascension", "corpus_christi", "mary_mother_of_god",
                       "immaculate_conception", "assumption", "joseph", "peter_paul", "all_saints"}
    if key in {"nativity", "immaculate_conception"}:
        return True
    if key == "ascension":
        return d.weekday() == 3
    if key in {"mary_mother_of_god", "assumption", "all_saints"}:
        return d.weekday() not in (0, 5)
    return False


@lru_cache(maxsize=None)
def year(gy: int, us: bool | None = None) -> tuple:
    """((date, Item), ...) for civil year gy, sorted."""
    us = US if us is None else us
    a = anchors(gy, us)
    e = a["easter"]
    out = []

    def add(d, key, note=""):
        f = cd.FEASTS[key]
        out.append((d, Item(key, f["name"], f["rank"], f["kind"], f["text"], note,
                            obligation=_obligation(key, d, us))))

    for k, d in a.items():
        if k == "easter":
            add(d, "pascha")
        elif k in cd.FEASTS:
            note = ""
            if us and k == "epiphany":
                note = "In the United States the Epiphany is kept on the Sunday between 2 and 8 January."
            if us and k == "ascension":
                note = "In the United States (Province of Anchorage-Juneau) the Ascension is kept on the Seventh Sunday of Easter."
            if us and k == "corpus_christi":
                note = "In the United States Corpus Christi is kept on the Sunday after Trinity Sunday."
            add(d, k, note)
    lent_item = cd.FEASTS["lent"]
    out.append((a["ash_wednesday"], Item("lent", lent_item["name"], "season", "season", lent_item["text"])))

    holy_week = {e - timedelta(days=i) for i in range(1, 8)}
    octave = {e + timedelta(days=i) for i in range(0, 8)}
    lent_sundays = {a["ash_wednesday"] + timedelta(days=4 + 7 * i) for i in range(5)}
    for k, (m, dd) in FIXED.items():
        d = date(gy, m, dd)
        note = ""
        if k == "annunciation":
            if d in holy_week or d in octave:
                d, note = e + timedelta(days=8), "Moved from 25 March, which falls in Holy Week or the Easter octave."
            elif d in lent_sundays:
                d, note = d + timedelta(days=1), "Moved from 25 March, a Sunday of Lent."
        elif k == "joseph":
            if d in holy_week:
                d, note = a["palm_sunday"] - timedelta(days=1), "Moved from 19 March, which falls in Holy Week."
            elif d in lent_sundays:
                d, note = d + timedelta(days=1), "Moved from 19 March, a Sunday of Lent."
        elif k == "immaculate_conception" and d.weekday() == 6:
            d, note = d + timedelta(days=1), "Moved from 8 December, the Second Sunday of Advent."
        elif k == "nativity_john_baptist" and d == a["sacred_heart"]:
            d, note = d - timedelta(days=1), "Moved from 24 June, the day of the Sacred Heart."
        add(d, k, note)

    solemn = {d for d, it in out if it.rank in ("feast_of_feasts", "solemnity", "triduum")}
    lent = a["ash_wednesday"] + timedelta(days=1), a["holy_thursday"]
    for s in cd.SAINTS + [x for x in cd.EXTRA if us or x["rank"] != "us_feast"]:
        d = date(gy, s["month"], s["day"])
        it = Item(s["key"], s["name"], s["rank"], "saint", s["text"], s.get("src", ""))
        if s["rank"] == "us_feast":
            it.kind = "feast"
        if d.weekday() == 6 or d in solemn or d in holy_week or d in octave or d == a["ash_wednesday"]:
            if s["rank"] != "patronal":
                it.kept = False
                it.note = (it.note + " " if it.note else "") + "Not kept this year: the day gives way to a Sunday or a greater feast."
        elif lent[0] <= d <= lent[1] and s["rank"] in ("saint", "memorial"):
            it.note = (it.note + " " if it.note else "") + "In Lent a memorial is only commemorated."
        out.append((d, it))
    order = {"feast_of_feasts": 0, "triduum": 1, "solemnity": 1, "patronal": 2, "feast": 2, "major": 3,
             "us_feast": 3, "fast_day": 3, "season": 4, "memorial": 5, "saint": 5, "commemoration": 6}
    out = [(d, it) for d, it in out if d.year == gy]
    out.sort(key=lambda t: (t[0], not t[1].kept, order.get(t[1].rank, 9), t[1].key))
    return tuple(out)


def season(d: date, us: bool | None = None) -> str:
    us = US if us is None else us
    a = anchors(d.year, us)
    if d >= a["advent_1"] and d < date(d.year, 12, 25):
        return "advent"
    if d >= date(d.year, 12, 25) or d <= a["baptism_of_the_lord"]:
        return "christmas"
    if a["ash_wednesday"] <= d < a["holy_thursday"]:
        return "lent"
    if a["holy_thursday"] <= d < a["easter"]:
        return "triduum"
    if a["easter"] <= d <= a["pentecost"]:
        return "easter"
    return "ordinary"


def sunday_name(d: date, us: bool | None = None) -> str:
    if d.weekday() != 6:
        return ""
    us = US if us is None else us
    a = anchors(d.year, us)
    s = season(d, us)
    if s == "advent":
        return f"{_ordinal((d - a['advent_1']).days // 7 + 1)} Sunday of Advent"
    if s == "lent":
        if d == a["palm_sunday"]:
            return "Palm Sunday of the Passion of the Lord"
        return f"{_ordinal((d - a['ash_wednesday']).days // 7 + 1)} Sunday of Lent"
    if s == "easter":
        n = (d - a["easter"]).days // 7 + 1
        if d == a["ascension"]:
            return "The Ascension of the Lord"
        return "Easter Sunday" if n == 1 else ("Pentecost Sunday" if n == 8 else f"{_ordinal(n)} Sunday of Easter")
    if s == "christmas":
        if d == a["holy_family"]:
            return "The Holy Family"
        if d == a["epiphany"]:
            return "The Epiphany of the Lord"
        if d == a["baptism_of_the_lord"]:
            return "The Baptism of the Lord"
        return "Second Sunday after Christmas" if d.month == 1 else ""
    if d < a["ash_wednesday"]:
        n = (d - a["baptism_of_the_lord"]).days // 7 + 1
        if a["baptism_of_the_lord"].weekday() == 0:
            n = (d - a["baptism_of_the_lord"]).days // 7 + 2
    else:
        n = 34 - (a["christ_the_king"] - d).days // 7
    if d == a["christ_the_king"]:
        return "Our Lord Jesus Christ, King of the Universe (34th Sunday in Ordinary Time)"
    if d == a["trinity_sunday"]:
        return "The Most Holy Trinity"
    if us and d == a["corpus_christi"]:
        return "The Most Holy Body and Blood of Christ"
    return f"{_ordinal(n)} Sunday in Ordinary Time"


def _colour(d: date, s: str, items: list, sunday: str, us: bool) -> str:
    for it in items:
        if not it.kept or it.kind == "season":
            continue
        if it.key in RED:
            return "red"
        if it.key == "all_souls":
            return "violet"
        if it.rank in ("feast_of_feasts", "solemnity", "feast", "patronal", "us_feast", "triduum") \
                and it.key not in ("ash_wednesday", "holy_saturday"):
            return "white"
    if sunday.startswith("Third Sunday of Advent") or sunday.startswith("Fourth Sunday of Lent"):
        return "rose"
    return {"advent": "violet", "lent": "violet", "triduum": "violet", "christmas": "white", "easter": "white"}.get(
        s, "green")


def day(d: date, us: bool | None = None) -> CathDay:
    us = US if us is None else us
    items = [it for g, it in year(d.year, us) if g == d]
    s = season(d, us)
    sun = sunday_name(d, us)
    return CathDay(d, items, s, _colour(d, s, items, sun, us), sun)


def major(d: date, us: bool | None = None) -> list[Item]:
    """Easter, the solemnities, the Triduum, Ash Wednesday and Nulato's patronal feast: for the Moon page."""
    return [it for it in day(d, us).items if it.kept and it.rank in MAJOR_RANKS]


def note(item: Item) -> str:
    return item.text + (f" {item.note}" if item.note else "")
