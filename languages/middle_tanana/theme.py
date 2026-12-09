# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Colors of Sky Unenh (Middle Tanana): lichen and snow, birch bark, a spruce-green rim, red ochre and beadwork.

The shared styles are in core/theme_base.py; this file holds this language's colors, its header and the helper
that tags Middle Tanana text with its ISO 639-3 code (taa).
"""
from __future__ import annotations

import streamlit as st

import rockart
import theme_base as tb
from theme_base import LT_FONT, SERIF, card  # noqa: F401  (pages use theme.card and the fonts)

P = tb.palette(ICE="#edf3ea", RIM="#245a40", TODAY="#245a40", OCHRE="#882b1b", NIGHT="#e1e6ee",
               BEADS=tb.beads("#245a40", "#c22a2e"), HEADER_RGBA="rgba(237, 243, 234, 0.94)")
ICE, SNOW, BIRCH, TAN, RIM, OCHRE = P.ICE, P.SNOW, P.BIRCH, P.TAN, P.RIM, P.OCHRE
INK, MUTED, LINK, NIGHT, TODAY, BEADS = P.INK, P.MUTED, P.LINK, P.NIGHT, P.TODAY, P.BEADS
ISO = "taa"


def apply():
    tb.apply(P)


def mt(text: str, cls: str = "sd-lt-i") -> str:
    """Middle Tanana text, tagged with its ISO 639-3 code (taa) for the browser and screen readers."""
    return tb.span(text, ISO, cls)


def header():
    st.html(tb.header_html(rockart.img('three_figures', 76, 'Moose Creek Bluff pictograph (Giddings figure e)'), 'Sky Unenh',
                           f"{mt('unenh')} 'the month of' · a Middle Tanana Dene calendar of moons, from NASA JPL astronomy"))


def beads() -> str:
    return tb.beads_html()
