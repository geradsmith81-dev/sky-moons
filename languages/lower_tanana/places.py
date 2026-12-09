# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The starting places offered for this language (Lower Tanana presets). The place search itself is core/places.py.

Preset coordinates are approximate town centers. Lower Tanana names ("lt") are from the Lower Tanana Dene
Dictionary (Kari 2024), page given in "page".
"""
from __future__ import annotations

AK = "America/Anchorage"
PRESETS = [
    {"name": "Troth Yeddha' (UAF), Fairbanks", "lt": "Troth Yeddha'", "lt_gloss": "Indian potato ridge", "page": 471,
     "country": "US", "lat": 64.8584, "lon": -147.8239, "tz": AK},
    {"name": "Fairbanks", "lt": "", "country": "US", "lat": 64.8378, "lon": -147.7164, "tz": AK},
    {"name": "Minto", "lt": "Menhti", "lt_gloss": "among the lakes (Minto Flats)", "page": 72,
     "country": "US", "lat": 64.8836, "lon": -149.1883, "tz": AK},
    {"name": "Nenana", "lt": "Toghotili", "lt_gloss": "long object that is floating (Nenana village and bluff)",
     "page": 363, "country": "US", "lat": 64.5636, "lon": -149.0931, "tz": AK},
    {"name": "Manley Hot Springs", "lt": "Tu Nadheɬdenh", "lt_gloss": "hot water place", "page": 144,
     "country": "US", "lat": 64.9978, "lon": -150.6339, "tz": AK},
    {"name": "Salcha", "lt": "", "country": "US", "lat": 64.5225, "lon": -146.9269, "tz": AK},
]
