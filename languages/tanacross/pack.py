# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Tanacross: what the app needs to know about this language (see docs/ADDING_A_LANGUAGE.md).

The language's own modules sit beside this file: words.py (every Tanacross word and its source), lunar.py (how its
moons and years are counted), pages.py and popups.py (what each page shows), wheel.py, lore.py, subsistence.py,
places.py (starting places) and theme.py (colors and header).
"""
import adfg

ID = "tanacross"
NAME = "Tanacross"                       # shown in the language picker
TITLE = "Sky Gheldzeey"                     # the calendar's own name, shown in its header
ORDER = 30                       # position in the picker
ICON = "assets/icons/tanacross.png"
ISO = "tcb"

PLACE_FIELD = "tc"                   # the key of the Tanacross place name in places.PRESETS
PRESET_LABEL = "…or a place in Tanacross country"


def place_note(place: dict) -> str:
    """The caption under the place settings: the place's Tanacross name and its source, or ''."""
    if not place.get(PLACE_FIELD):
        return ""
    return f"{place['tc']}: '{place.get('tc_gloss', '')}' ({place.get('src')})"


PAGE_LABELS = {"Cycle": "12 and 13 moons", "Reading": "Reading Tanacross"}

# Church calendars offered on the settings panel: (key, label, help, on by default)
CHURCHES = [
    ("church", "Show the Episcopal (Anglican) calendar", "The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024.", True),
    ("orthodox", "Show the Alaska Orthodox calendar", "Orthodox Church in America, Diocese of Sitka and Alaska: Julian (Old) calendar, with Christmas on 7 January and the Orthodox Pascha.", True),
]

ADFG = {
    "groups": {
        "Units 12, 20D and 20E: Tanacross country (only where a row names them)": [
            "20D", "20E", "Unit 12", "Units 12", "also 12", "Delta"],
        "20B (Fairbanks, Minto Flats, Chena, Salcha)": adfg.FAIRBANKS_20B,
        "20A (Nenana-Wood River-Delta)": adfg.NENANA_20A,
        "20C (Kantishna-Toklat)": adfg.KANTISHNA_20C,
        "20F (Manley-Tanana-Yukon)": adfg.MANLEY_20F,
        "Tanana River fisheries (District 6)": adfg.TANANA_FISHERIES,
    },
    "default": "first",         # which groups are ticked at first: "all" or "first"
    "gap": ("Units 12, 20D and 20E, where Tanacross, Tok, Dot Lake, Healy Lake and Ketchumstuk are, are NOT compiled "
            "in this table: their moose, caribou and sheep seasons are missing. Shown are the rows for all of Unit "
            "20, the Northern zone or the state, and rows that name these units with others. Check the ADF&G "
            "booklets for Units 12, 20D and 20E."),
}

SOURCES = ("Tanacross words: Arnold and Holton, Tanacross Learners' Dictionary (2009); McRoy, Beginning Tanacross "
           "Dictionary (1973); and the ethnographies cited. Forms marked 'check' are composed or derived by this app, "
           "by Lower and Middle Tanana patterns, and need checking with speakers. Sky lore comparisons: Cannon 2021. "
           "Seasonal round: Haynes and Simeone 2007; Simeone 1990, 1998; Smith 2020.")
