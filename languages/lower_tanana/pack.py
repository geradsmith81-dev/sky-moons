# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Lower Tanana: what the app needs to know about this language (see docs/ADDING_A_LANGUAGE.md).

The language's own modules sit beside this file: words.py (every Lower Tanana word and its source), lunar.py (how its
moons and years are counted), pages.py and popups.py (what each page shows), wheel.py, lore.py, subsistence.py,
places.py (starting places) and theme.py (colors and header).
"""
import adfg

ID = "lower_tanana"
NAME = "Lower Tanana"                       # shown in the language picker
TITLE = "Sky Dodetili"                     # the calendar's own name, shown in its header
ORDER = 10                       # position in the picker
ICON = "assets/icons/lower_tanana.png"
ISO = "taa"

PLACE_FIELD = "lt"                   # the key of the Lower Tanana place name in places.PRESETS
PRESET_LABEL = "…or a Tanana Valley place"


def place_note(place: dict) -> str:
    """The caption under the place settings: the place's Lower Tanana name and its source, or ''."""
    if not place.get(PLACE_FIELD):
        return ""
    return f"{place['lt']}: '{place.get('lt_gloss', '')}' (LTDD p. {place.get('page')})"


PAGE_LABELS = {"Cycle": "19-year cycle", "Reading": "Reading Lower Tanana"}

# Church calendars offered on the settings panel: (key, label, help, on by default)
CHURCHES = [
    ("church", "Show the Episcopal (Anglican) calendar", "The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024.", True),
    ("orthodox", "Show the Alaska Orthodox calendar", "Orthodox Church in America, Diocese of Sitka and Alaska: Julian (Old) calendar, with Christmas on 7 January and the Orthodox Pascha.", True),
]

ADFG = {
    "groups": dict(adfg.AREA_GROUPS),
    "default": "all",           # which groups are ticked at first: "all" or "first"
    "gap": (""),
}

SOURCES = ("Lower Tanana words: Lower Tanana Dene Dictionary (Kari 2024). Sky lore: also Cannon 2021.")
