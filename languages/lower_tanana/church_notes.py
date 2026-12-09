# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Episcopal summaries for the Lower Tanana pages, read from the shared notes (core/episcopal_notes.py).

The Lower Tanana pages were written for an older set of notes with its own names (SOURCE, note(), season(),
devotion()). This module gives them those names on top of the one set of summaries that every language now shares.
"""
from __future__ import annotations

import episcopal_notes as en

SOURCE = en.CREDIT

# The customary color of each holy season (Book of Common Prayer custom), with the shared summary.
_COLOURS = {"Advent": "blue (or violet)", "Christmas": "white", "Epiphany": "white",
            "Season after the Epiphany": "green", "Lent": "violet (or unbleached linen)",
            "Holy Week": "red (or violet)", "Easter": "white", "Pentecost": "red", "Season after Pentecost": "green"}
SEASONS = {name: (_COLOURS.get(name, ""), text) for name, text in en.SEASONS.items()}


def note(name: str) -> str:
    """The summary for a feast, fast, Sunday or commemoration named exactly as the calendar names it."""
    return en.note(name)


def season(name: str) -> tuple[str, str]:
    """(customary color, summary) for a holy season."""
    return SEASONS.get(name, ("", ""))


def devotion(text: str) -> str:
    """Notes for each part of a devotion line such as 'Weekday of Lent; Ember Day'."""
    parts = [p.strip() for p in text.split(";")]
    return " ".join(en.DEVOTIONS.get(p) or en.SEASONS.get(p, "") for p in parts if p in en.DEVOTIONS or p in en.SEASONS)
