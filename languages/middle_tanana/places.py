# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The starting places offered for this language (Middle Tanana presets). The place search itself is core/places.py.

Preset coordinates are approximate (town centers, or the place named). Middle Tanana names ("mt") are from the
Middle Tanana Dene lexicon, line given in "line".
"""
from __future__ import annotations

AK = "America/Anchorage"
PRESETS = [
    {"name": "Salcha", "mt": "Sah Cheeget", "mt_gloss": "Salcha village site, mouth of Salcha River", "line": 3371,
     "country": "US", "lat": 64.5225, "lon": -146.9269, "tz": AK},
    {"name": "Harding-Birch Lakes", "mt": "Xaaleeghe Bene'", "mt_gloss": "Harding Lake, lit. 'whitefish lake'",
     "line": 14160, "country": "US", "lat": 64.3325, "lon": -146.7798, "tz": AK},
    {"name": "Big Delta (Goodpaster River mouth)", "mt": "Jiiz Cheege",
     "mt_gloss": "mouth of Goodpaster River, Goodpaster village site, lit. 'camprobber mouth'", "line": 10735,
     "country": "US", "lat": 64.1714, "lon": -145.6267, "tz": AK},
    {"name": "Healy Lake", "mt": "Bendees Cheege", "mt_gloss": "Healy Lake village, lit. 'shallows lake mouth'",
     "line": 5079, "country": "US", "lat": 63.9888, "lon": -144.7082, "tz": AK},
    {"name": "Moose Creek Bluff", "mt": "Ddheł Edeeniileni", "mt_gloss": "Moose Creek Bluff, lit. 'mountain that "
     "current flows against'", "line": 14268, "country": "US", "lat": 64.70, "lon": -147.13, "tz": AK},
    {"name": "Fairbanks", "mt": "", "country": "US", "lat": 64.8378, "lon": -147.7164, "tz": AK},
]
