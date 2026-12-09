# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Colors of Sky Dołt'ol (Koyukon): river ice and snow, birch bark, a Yukon-night indigo rim, red ochre and beadwork.

The shared styles are in core/theme_base.py; this file holds this language's colors, its header and the helper
that tags Koyukon text with its ISO 639-3 code (koy).
"""
from __future__ import annotations

import streamlit as st

import rockart
import theme_base as tb
from theme_base import LT_FONT, SERIF, card  # noqa: F401  (pages use theme.card and the fonts)

P = tb.palette(ICE="#eaf1f6", RIM="#34306b", TODAY="#34306b", OCHRE="#882b1b", NIGHT="#e1e6ee",
               BEADS=tb.beads("#34306b", "#245a40"), HEADER_RGBA="rgba(237, 243, 234, 0.94)")
ICE, SNOW, BIRCH, TAN, RIM, OCHRE = P.ICE, P.SNOW, P.BIRCH, P.TAN, P.RIM, P.OCHRE
INK, MUTED, LINK, NIGHT, TODAY, BEADS = P.INK, P.MUTED, P.LINK, P.NIGHT, P.TODAY, P.BEADS
ISO = "koy"


def apply():
    tb.apply(P)


def tn(text: str, cls: str = "sd-lt-i") -> str:
    """Koyukon text, tagged with its ISO 639-3 code (koy) for the browser and screen readers."""
    return tb.span(text, ISO, cls)


MOON_WORD = "dołt'ol"   # KAD p. 550


def header():
    st.html(tb.header_html(rockart.img('three_figures', 76, 'Moose Creek Bluff pictograph (Giddings figure e)'), "Sky Dołt'ol",
                           f"{tn("dołt'ol")} 'moon' · a Koyukon (Denaakk'e) calendar of moons, with the Catholic year, from NASA JPL astronomy"))


def beads() -> str:
    return tb.beads_html()
