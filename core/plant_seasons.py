# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Estimated harvest seasons for the plants and materials that the sources list without a season.

The plants were used all through the year, but each was gathered at a certain time. Where the dictionaries and
ethnographies give no season, each language's subsistence.py gives an estimate in PLANT_SEASONS, in the same order
as its plant list: (when, months, what) or None where no harvest season applies. These estimates are this app's
own, from general Interior Alaska practice (when bark peels, pitch runs, berries ripen and the ground thaws). They
are always marked "estimate" and kept apart from the sourced notes.
"""
from __future__ import annotations

import html
import re

esc = html.escape

MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")
NOTE = ("Used through the year. Harvest times marked \"estimate\" are this app's own estimates from general Interior "
        "Alaska practice, not from the sources; please check them with elders and speakers.")


def tag() -> str:
    return "<span class='sd-tag est' title=\"This app's estimate, not from the sources\">estimate</span>"


def line(est) -> str:
    """The estimate line shown under a plant note ('' when no harvest season applies)."""
    if not est:
        return ""
    when, _months, _what = est
    return f"<div class='sd-est'>{tag()} Harvest: {esc(when)}</div>"


def months_in(greg: str) -> set[int]:
    """The calendar months that a moon's English label names ('August-September' -> {8, 9})."""
    return {i + 1 for i, m in enumerate(MONTHS) if re.search(rf"\b{m}\b", greg or "")}


def for_moon(greg: str, estimates) -> list:
    """The estimated harvests (what, when) that fall in a moon whose English label is greg."""
    months = months_in(greg)
    return [(what, when) for est in estimates if est for when, ms, what in [est] if months & set(ms)]


def moon_html(greg: str, estimates) -> str:
    rows = for_moon(greg, estimates)
    if not rows:
        return ""
    return ("<div class='sd-note' style='margin-top:.35rem'><b>Gathering</b> " + tag() + " "
            + "; ".join(f"{esc(what)} ({esc(when)})" for what, when in rows)
            + ". <span class='sd-muted'>See the plants card above.</span></div>")
