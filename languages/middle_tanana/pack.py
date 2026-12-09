# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Middle Tanana: what the app needs to know about this language (see docs/ADDING_A_LANGUAGE.md).

The language's own modules sit beside this file: words.py (every Middle Tanana word and its source), lunar.py (how its
moons and years are counted), pages.py and popups.py (what each page shows), wheel.py, lore.py, subsistence.py,
places.py (starting places) and theme.py (colors and header).
"""
import adfg

ID = "middle_tanana"
NAME = "Middle Tanana"                       # shown in the language picker
TITLE = "Sky Unenh"                     # the calendar's own name, shown in its header
ORDER = 20                       # position in the picker
ICON = "assets/icons/middle_tanana.png"
ISO = "taa"

PLACE_FIELD = "mt"                   # the key of the Middle Tanana place name in places.PRESETS
PRESET_LABEL = "…or a Tanana Valley place"


def place_note(place: dict) -> str:
    """The caption under the place settings: the place's Middle Tanana name and its source, or ''."""
    if not place.get(PLACE_FIELD):
        return ""
    return f"{place['mt']}: '{place.get('mt_gloss', '')}' (MT lexicon l. {place.get('line')})"


PAGE_LABELS = {"Cycle": "12 and 13 moons", "Reading": "Reading Middle Tanana"}

# Church calendars offered on the settings panel: (key, label, help, on by default)
CHURCHES = [
    ("church", "Show the Episcopal (Anglican) calendar", "The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024.", True),
    ("orthodox", "Show the Alaska Orthodox calendar", "Orthodox Church in America, Diocese of Sitka and Alaska: Julian (Old) calendar, with Christmas on 7 January and the Orthodox Pascha.", True),
]

ADFG = {
    "groups": {
        "20D and Delta (only where a row names them)": ["20D", "Delta"],
        "20B (Fairbanks, Minto Flats, Chena, Salcha)": adfg.FAIRBANKS_20B,
        "20A (Nenana-Wood River-Delta)": adfg.NENANA_20A,
        "20C (Kantishna-Toklat)": adfg.KANTISHNA_20C,
        "20F (Manley-Tanana-Yukon)": adfg.MANLEY_20F,
        "Tanana River fisheries (District 6)": adfg.TANANA_FISHERIES,
    },
    "default": "all",           # which groups are ticked at first: "all" or "first"
    "gap": ("Unit 20D (Delta, the Goodpaster River and Healy Lake) is not compiled in this table; only rows that "
            "name 20D together with other units are shown. Check the ADF&G booklets for 20D."),
}

SOURCES = ("Middle Tanana words: Middle Tanana Dene lexicon (Kari, v. 2.3); forms marked 'check' are composed or "
           "derived by this app and need checking with speakers. Sky lore comparisons: Cannon 2021. Goodpaster and Big "
           "Delta: Mishler 1986.")
