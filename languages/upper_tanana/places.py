# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The starting places offered for this language (Upper Tanana presets). The place search itself is core/places.py.

Preset coordinates are approximate (village sites or the place named). Upper Tanana names ("ut") are given only
where the Tetlin Dictionary writes them; "src" names the page.
"""
from __future__ import annotations

AK = "America/Anchorage"
PRESETS = [
    {"name": "Tetlin", "ut": "", "ut_gloss": "", "src": "",
     "country": "US", "lat": 63.1369, "lon": -142.5203, "tz": AK},
    {"name": "Northway Village", "ut": "Naabia Niign", "ut_gloss": "Northway village", "src": "TD NV p. 13",
     "country": "US", "lat": 62.9594, "lon": -141.9358, "tz": AK},
    {"name": "Tok", "ut": "", "ut_gloss": "", "src": "", "country": "US", "lat": 63.3367, "lon": -142.9856, "tz": AK},
    {"name": "Tanacross", "ut": "", "ut_gloss": "", "src": "",
     "country": "US", "lat": 63.3762, "lon": -143.3570, "tz": AK},
    {"name": "Lake Mansfield (Mansfield village)", "ut": "Dihthaadn", "ut_gloss": "Mansfield Village",
     "src": "TD NV p. 12", "country": "US", "lat": 63.4836, "lon": -143.4111, "tz": AK},
    {"name": "Fairbanks", "ut": "", "ut_gloss": "", "src": "", "country": "US", "lat": 64.8378, "lon": -147.7164,
     "tz": AK},
]
