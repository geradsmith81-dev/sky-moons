# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The starting places offered for this language (Koyukon-country presets). The place search itself is core/places.py.

Preset coordinates are approximate (village sites). Koyukon names ("ut") are given only where the Koyukon Athabaskan
Dictionary writes them; "src" names the page.
"""
from __future__ import annotations

AK = "America/Anchorage"


def _p(name, lat, lon, ut="", gloss="", src=""):
    return {"name": name, "ut": ut, "ut_gloss": gloss, "src": src, "country": "US", "lat": lat, "lon": lon, "tz": AK}


PRESETS = [
    _p("Nulato", 64.7194, -158.1031, "Noolaaghe Doh", "Nulato", "KAD p. 381"),
    _p("Kaltag", 64.3272, -158.7219, "Ggaał Doh", "Kaltag", "KAD p. 200"),
    _p("Koyukuk", 64.8803, -157.7006),
    _p("Galena", 64.7433, -156.9275),
    _p("Ruby", 64.7394, -155.4869),
    _p("Huslia", 65.6986, -156.3997, "Ts'aateyhdenaade kk'onh Denh", "Huslia", "KAD p. 364"),
    _p("Hughes", 66.0489, -154.2556),
    _p("Allakaket", 66.5656, -152.6456),
    _p("Tanana", 65.1719, -152.0789, "Noochu Loghoyet", "Tanana village", "KAD p. 491"),
    _p("Rampart", 65.5047, -150.1400),
    _p("Stevens Village", 66.0064, -149.0919),
    _p("Lake Minchumina", 63.8828, -152.3122),
    _p("Fairbanks", 64.8378, -147.7164),
]
