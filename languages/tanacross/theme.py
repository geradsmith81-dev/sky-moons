# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Colors of Sky Gheldzeey (Tanacross): lake ice and snow, birch bark, a lake-blue rim, red ochre and beadwork.

The shared styles are in core/theme_base.py; this file holds this language's colors, its header and the helper
that tags Tanacross text with its ISO 639-3 code (tcb).
"""
from __future__ import annotations

import streamlit as st

import rockart
import theme_base as tb
from theme_base import LT_FONT, SERIF, card  # noqa: F401  (pages use theme.card and the fonts)

P = tb.palette(ICE="#eaf1f6", RIM="#1f5a85", TODAY="#1f5a85", OCHRE="#882b1b", NIGHT="#e1e6ee",
               BEADS=tb.beads("#1f5a85", "#245a40"), HEADER_RGBA="rgba(237, 243, 234, 0.94)")
ICE, SNOW, BIRCH, TAN, RIM, OCHRE = P.ICE, P.SNOW, P.BIRCH, P.TAN, P.RIM, P.OCHRE
INK, MUTED, LINK, NIGHT, TODAY, BEADS = P.INK, P.MUTED, P.LINK, P.NIGHT, P.TODAY, P.BEADS
ISO = "tcb"


def apply():
    tb.apply(P)


def tn(text: str, cls: str = "sd-lt-i") -> str:
    """Tanacross text, tagged with its ISO 639-3 code (tcb) for the browser and screen readers."""
    return tb.span(text, ISO, cls)


def header():
    st.html(tb.header_html(rockart.img('three_figures', 76, 'Moose Creek Bluff pictograph (Giddings figure e)'), 'Sky Gheldzeey',
                           f"{tn('gheldzeey')} 'moon' · a Tanacross Dene calendar of moons, from NASA JPL astronomy"))


def beads() -> str:
    return tb.beads_html()
