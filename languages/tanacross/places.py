# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The starting places offered for this language (Tanacross presets). The place search itself is core/places.py.

Preset coordinates are approximate (village sites or the place named). Tanacross names ("tc") are given only where
a source writes them; "src" names the source.
"""
from __future__ import annotations

AK = "America/Anchorage"
PRESETS = [
    {"name": "Tanacross", "tc": "", "tc_gloss": "", "src": "",
     "country": "US", "lat": 63.3762, "lon": -143.3570, "tz": AK},
    {"name": "Lake Mansfield (Mansfield village)", "tc": "Dihthâad", "tc_gloss": "Mansfield Village", "src": "TLD 'Mansfield'",
     "country": "US", "lat": 63.4836, "lon": -143.4111, "tz": AK},
    {"name": "Dihthâad (Fish Creek below Mansfield)", "tc": "Dihthâad", "tc_gloss": "deep creek",
     "src": "Haynes and Simeone 2007 p. 28", "country": "US", "lat": 63.455, "lon": -143.40, "tz": AK},
    {"name": "Ketchumstuk", "tc": "", "tc_gloss": "", "src": "",
     "country": "US", "lat": 64.0192, "lon": -142.5778, "tz": AK},
    {"name": "Dot Lake", "tc": "Kelt'áaddh Mĕnn'", "tc_gloss": "waterlily lake", "src": "TLD 'Dot Lake'",
     "country": "US", "lat": 63.6587, "lon": -144.0658, "tz": AK},
    {"name": "Healy Lake", "tc": "Menhdeescheeg", "tc_gloss": "shallows mouth lake", "src": "TLD 'Healy Lake'",
     "country": "US", "lat": 63.9888, "lon": -144.7082, "tz": AK},
    {"name": "Tok", "tc": "", "tc_gloss": "", "src": "", "country": "US", "lat": 63.3367, "lon": -142.9856, "tz": AK},
    {"name": "Fairbanks", "tc": "", "tc_gloss": "", "src": "", "country": "US", "lat": 64.8378, "lon": -147.7164,
     "tz": AK},
]
