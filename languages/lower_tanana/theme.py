# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Colors of Sky Dodetili (Lower Tanana): river ice and snow, birch bark, red ochre, a red rim and beadwork in red, black, white and yellow.

The shared styles are in core/theme_base.py; this file holds this language's colors, its header and the helper
that tags Lower Tanana text with its ISO 639-3 code (taa).
"""
from __future__ import annotations

import streamlit as st

import rockart
import theme_base as tb
from theme_base import LT_FONT, SERIF, card  # noqa: F401  (pages use theme.card and the fonts)

P = tb.palette(ICE="#eaf3f9", RIM="#c22a2e", TODAY="#c22a2e", OCHRE="#93301f", NIGHT="#d6dde8",
               BEADS=tb.beads("#c22a2e", "#e0a526"), HEADER_RGBA="rgba(234, 243, 249, 0.94)")
ICE, SNOW, BIRCH, TAN, RIM, OCHRE = P.ICE, P.SNOW, P.BIRCH, P.TAN, P.RIM, P.OCHRE
INK, MUTED, LINK, NIGHT, TODAY, BEADS = P.INK, P.MUTED, P.LINK, P.NIGHT, P.TODAY, P.BEADS
ISO = "taa"


def apply():
    tb.apply(P)


def lt(text: str, cls: str = "sd-lt-i") -> str:
    """Lower Tanana text, tagged with its ISO 639-3 code (taa) for the browser and screen readers."""
    return tb.span(text, ISO, cls)


def header():
    st.html(tb.header_html(rockart.img('circle', 76, 'Moose Creek Bluff pictograph (Giddings figure g)'), 'Sky Dodetili',
                           f"{lt("bek'et dranh dodetili")} 'calendar' · a Lower Tanana Dene calendar of moons, from NASA JPL astronomy"))


def beads() -> str:
    return tb.beads_html()
