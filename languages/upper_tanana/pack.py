# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Upper Tanana: what the app needs to know about this language (see docs/ADDING_A_LANGUAGE.md).

The language's own modules sit beside this file: words.py (every Upper Tanana word and its source), lunar.py (how its
moons and years are counted), pages.py and popups.py (what each page shows), wheel.py, lore.py, subsistence.py,
places.py (starting places) and theme.py (colors and header).
"""
import adfg

ID = "upper_tanana"
NAME = "Upper Tanana"                       # shown in the language picker
TITLE = "Sky Ch'aldzeek"                     # the calendar's own name, shown in its header
ORDER = 40                       # position in the picker
ICON = "assets/icons/middle_tanana.png"
ISO = "tau"

PLACE_FIELD = "ut"                   # the key of the Upper Tanana place name in places.PRESETS
PRESET_LABEL = "…or a place in Upper Tanana country"


def place_note(place: dict) -> str:
    """The caption under the place settings: the place's Upper Tanana name and its source, or ''."""
    if not place.get(PLACE_FIELD):
        return ""
    return f"{place['ut']}: '{place.get('ut_gloss', '')}' ({place.get('src')})"


PAGE_LABELS = {"Cycle": "12 and 13 moons", "Reading": "Reading Upper Tanana"}

# Church calendars offered on the settings panel: (key, label, help, on by default)
CHURCHES = [
    ("church", "Show the Episcopal (Anglican) calendar", "The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024.", True),
    ("orthodox", "Show the Alaska Orthodox calendar", "Orthodox Church in America, Diocese of Sitka and Alaska: Julian (Old) calendar, with Christmas on 7 January and the Orthodox Pascha.", True),
]

ADFG = {
    "groups": {
        "Unit 12 (with 20D and 20E): Upper Tanana country (only where a row names them)": [
            "Unit 12", "Units 12", "also 12", "20D", "20E", "Delta"],
        "20B (Fairbanks, Minto Flats, Chena, Salcha)": adfg.FAIRBANKS_20B,
        "20A (Nenana-Wood River-Delta)": adfg.NENANA_20A,
        "20C (Kantishna-Toklat)": adfg.KANTISHNA_20C,
        "20F (Manley-Tanana-Yukon)": adfg.MANLEY_20F,
        "Tanana River fisheries (District 6)": adfg.TANANA_FISHERIES,
    },
    "default": "first",         # which groups are ticked at first: "all" or "first"
    "gap": ("Unit 12, where Tetlin, Northway and Tok are, and Units 20D and 20E next to it, are NOT compiled "
            "in this table: their moose, caribou and sheep seasons are missing. Shown are the rows for all of Unit "
            "20, the Northern zone or the state, and rows that name these units with others. Check the ADF&G "
            "booklets for Unit 12 (and 20D and 20E)."),
}

SOURCES = ("Upper Tanana words: Milanowski, Nee'aaneegn' Tetlin Dictionary (2007); forms marked 'check' are "
           "composed or derived by this app, by Lower Tanana patterns, and need checking with speakers. Moon names and "
           "seasonal round: McKennan 1959 and his 1929-30 field journals (Mishler and Simeone 2006). Sky lore "
           "comparisons: Cannon 2021. Neighboring rounds: Haynes and Simeone 2007; Simeone 1990, 1998; Smith 2020.")
