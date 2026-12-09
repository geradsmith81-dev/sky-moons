# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Koyukon: what the app needs to know about this language (see docs/ADDING_A_LANGUAGE.md).

The language's own modules sit beside this file: words.py (every Koyukon word and its source), lunar.py (how its
moons and years are counted), pages.py and popups.py (what each page shows), wheel.py, lore.py, subsistence.py,
places.py (starting places) and theme.py (colors and header).
"""
import adfg

ID = "koyukon"
NAME = "Koyukon"                       # shown in the language picker
TITLE = "Sky Dołt'ol"                     # the calendar's own name, shown in its header
ORDER = 50                       # position in the picker
ICON = "assets/icons/middle_tanana.png"
ISO = "koy"

PLACE_FIELD = "ut"                   # the key of the Koyukon place name in places.PRESETS
PRESET_LABEL = "…or a place in Koyukon country"


def place_note(place: dict) -> str:
    """The caption under the place settings: the place's Koyukon name and its source, or ''."""
    if not place.get(PLACE_FIELD):
        return ""
    return f"{place['ut']}: '{place.get('ut_gloss', '')}' ({place.get('src')})"


PAGE_LABELS = {"Cycle": "12 and 13 moons", "Reading": "Reading Koyukon"}

# Church calendars offered on the settings panel: (key, label, help, on by default)
CHURCHES = [
    ("catholic", "Show the Roman Catholic calendar", "The Latin Church (Roman Rite), with Our Lady of the Snows at Nulato.", True),
    ("church", "Show the Episcopal (Anglican) calendar", "The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024.", False),
    ("orthodox", "Show the Alaska Orthodox calendar", "Orthodox Church in America, Diocese of Sitka and Alaska: Julian (Old) calendar, with Christmas on 7 January and the Orthodox Pascha.", False),
]

ADFG = {
    "groups": {
        "20F and 20C: Tanana, Manley and the Kantishna (the eastern edge of Koyukon country)": [
            "20F", "Manley", "20C", "Kantishna", "Toklat"],
        "20B (Fairbanks, Minto Flats, Chena, Salcha)": adfg.FAIRBANKS_20B,
        "20A (Nenana-Wood River-Delta)": adfg.NENANA_20A,
        "Tanana River fisheries (District 6)": adfg.TANANA_FISHERIES,
    },
    "default": "first",         # which groups are ticked at first: "all" or "first"
    "gap": ("Units 21 (Nulato, Kaltag, Koyukuk, Galena, Ruby) and 24 (Huslia, Hughes, Allakaket), the heart of "
            "Koyukon country, and the Yukon River fisheries of Districts 4 and 5, are NOT compiled in this table "
            "(it was made for the Tanana Valley). Shown are Unit 20 and the Tanana fisheries, which reach "
            "Tanana, Manley and the Kantishna. Check the ADF&G booklets for Units 21 and 24 and the Yukon "
            "River."),
}

SOURCES = ("Koyukon words and month names: Jetté and Jones, Koyukon Athabaskan Dictionary (2000); forms marked "
           "'check' are not written there as used, and need checking with speakers. Seasonal round and mission "
           "history: Loyens 1966; Gudgel-Holmes 1991. The rock art is decoration from the Tanana Valley.")
