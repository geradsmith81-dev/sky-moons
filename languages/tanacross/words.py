# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Tanacross Dene words used by Sky Gheldzeey, with their sources and their standing.

Sources of the Tanacross forms:
  * Irene Arnold and Gary Holton (compilers), Tanacross Learners' Dictionary (Alaska Native Language Center, 2009;
    online as the ANKN Tanacross glossary), cited as "TLD 'March'" by its English headword. It gives the month
    names, the phases of the moon and the sun, sky, season, day, place and church words. The copy used is a PDF
    of the online dictionary's pages (printed 8 December 2026, supplied by Gerad Smith); every TLD form was read
    from the page images, with the dictionary's tone marks (á, â, ă, ĕ, ę̂) and underlined letters (s̲, s̲h̲, x̲, ł̲).
    The TLD spelling is used for these words;
  * [Nancy] McRoy, Beginning Tanacross Dictionary (typescript, August 1973, 16 pages), cited as "McRoy 1973 p. N"
    by the printed page, for the harvest, animal and other words, in McRoy's older spelling;
  * a few forms from the ethnographies the app uses (Simeone 1990, Simeone 1998, Haynes and Simeone 2007,
    Smith 2020), each with its page.

Every form carries a status:
  * "attested"  the form is written in the source at the page given, with the gloss given there;
  * "composed"  a phrase made only of attested Tanacross words, put together by this app. The words are attested;
                the phrase is not. It needs checking with speakers;
  * "derived"   a form built by this app, where the sources have none, by applying the word-formation patterns of
                the Lower Tanana Dene Dictionary (Kari 2024) and the Middle Tanana Dene lexicon (Kari, v. 2.3) to
                attested Tanacross words. ``how`` says how. It is a proposal only, and must be checked with
                speakers before it is used elsewhere.

Spelling follows McRoy 1973, transcribed from the typescript:
  * the barred l of the typescript is written ł;
  * a hook under a vowel (nasal vowel) is written with the ogonek: ą, ę, į, ǫ, ų. McRoy writes the vowel æ as
    "ae"; where both letters carry a hook the app writes ąę;
  * McRoy underlines some letters (for example xaey̲ 'spruce roots' beside xaey 'winter', and taed̲h̲ 'night').
    The list does not say what the underline means. The app keeps it, as a combining low line (U+0332) under each
    underlined letter. In the source strings below, underlined letters are written in square brackets.
  * the straight apostrophe ' is the glottal stop or marks a glottalized consonant. No tone is marked.
McRoy's spelling is older than the TLD's (for example McRoy gheldzey, ług, xaey; TLD gheldzeey, łuug, xey). Words
taken from the TLD keep its spelling; the rest keep McRoy's.
"""
from __future__ import annotations

import re
import unicodedata

SOURCE = "McRoy, Beginning Tanacross Dictionary (1973)"
SOURCE_SHORT = "McRoy 1973"
UL = "̲"            # combining low line: McRoy's underline

STATUS_LABEL = {"attested": "attested",
                "composed": "phrase composed by the app from attested Tanacross words: check with speakers",
                "derived": "derived by the app from Lower and Middle Tanana patterns: check with speakers"}


def u(s: str) -> str:
    """'tae[dh]' -> 'taed̲h̲': letters in square brackets are underlined, as in McRoy's typescript."""
    return unicodedata.normalize("NFC", re.sub(r"\[([^\]]+)\]", lambda m: "".join(c + UL for c in m.group(1)), s))


def W(tc: str, gloss: str, src: str = "", status: str = "attested", how: str = "", lit: str | None = None,
      reading: str = "") -> dict:
    """One word or phrase with its source. ``reading``: a note on letters that could not be read clearly."""
    return dict(tc=u(tc), gloss=gloss, src=src, status=status, how=how, lit=lit, reading=reading)


def ld(entry: str) -> str:
    """'TLD 'March'': the Tanacross Learners' Dictionary entry with this English headword."""
    return f"TLD '{entry}'"


TLD = "Arnold and Holton, Tanacross Learners' Dictionary (2009)"
# ``reading`` is kept for any form whose letters could not be read clearly in the source (none at present).


def mc(p: int) -> str:
    return f"{SOURCE_SHORT} p. {p}"


def ref(w: dict) -> str:
    """'McRoy 1973 p. 6', or 'not in the sources'."""
    return w.get("src") or "not in the sources"


# 'month': the TLD gives saa 'month' (and saa 'sun'); five of its month names are 'X s̲ăa'', with the possessed form.
ZAA_HOW = ("The TLD gives saa for both 'sun' and 'month' (entries 'sun', 'month'), and five of its month names are "
           "'X s̲ăa'' with the possessed form s̲ăa' (underlined s, breve on the a): Ch'es̲h̲ăan' S̲ăa' 'eagle month', "
           "Ch'etthaayh S̲ăa', Ch'egaay S̲ăa', Demee S̲ăa', łdíikeey s̲ăa'. Middle Tanana does the same with saa, "
           "zaa' 'sun; month' (MT lexicon l. 25745).")

# ----------------------------------------------------------------------------------------------- moons
# Eleven of the twelve names are the TLD's month names (attested). The TLD has no name for August, so the app
# derives one; the 13th moon is derived too. The year begins in the fall, as McKennan's Upper Tanana year began with
# the moose-rutting moon. Fields: key, tc (main form), short (English label on the wheel), lit (literal
# translation, the TLD's where it gives one), greg (Gregorian month), month (the month the subsistence notes are
# filed under), src, status, how, parts, mckennan (McKennan's Upper Tanana moon for that month, as summarized by
# Davis 1976), season, motif (rock-art motif; decoration only), notes ((text, source)), reading.
MCK = "McKennan 1959, as summarized by Davis 1976"


def _moon(key, tc, short, lit, greg, month, how, parts, mckennan, season, motif, notes, src="", status="attested",
          reading=""):
    return dict(key=key, tc=u(tc), short=short, lit=lit, greg=greg, month=month, src=src, status=status, how=how,
                parts=[(u(a), b) for a, b in parts], mckennan=mckennan, season=season, motif=motif, notes=notes,
                alt=[], reading=reading)


MOONS = [
    _moon("s01", "wunenh ch'et'ą̆ą' dit-tsiig", "yellow leaves", "month when the leaves turn yellow", "September", 9,
          "The TLD's name for September. wunenh 'month of' is the Middle Tanana unenh; ch'et'ą̆ą' is 'leaf' (TLD "
          "'leaf'; McRoy ch'aet'ąą', p. 5).", [], "the moon when the animals grow their winter coats", "fall",
          "raven_box",
          [("The first moon. The year begins in the fall, as McKennan's Upper Tanana year began with the "
            "moose-rutting moon and the Middle Tanana year in September.", "Smith 2020 p. 71; " + MCK),
           ("Middle Tanana has the same name a month earlier: ch'et'ąą' tsiik zaa' 'yellow leaves month' (August).",
            "MT lexicon l. 21101")],
          src=ld("September")),
    _moon("s02", "nén' tenh k'et", "frozen ground", "frozen ground month", "October", 10,
          "The TLD's name for October. The same words begin nén' tenh k'ĕdz' 'falltime' (TLD 'fall (season)').",
          [], "the bull moose rutting moon", "fall", "winter_sled",
          [("McKennan's Upper Tanana October moon is the moose-rutting moon.", MCK)], src=ld("October")),
    _moon("s03", "Demee [S]ăa'", "sheep", "sheep month", "November", 11,
          "The TLD's name for November. demee 'Dall sheep' (TLD 'sheep').", [], "the sheep rutting moon", "winter",
          "yaachox",
          [("Sheep rut in November; McKennan's Upper Tanana November moon is the sheep-rutting moon.", MCK)],
          src=ld("November")),
    _moon("s04", "wunenh nach'ehjedh", "December", "December (the TLD gives no literal translation)",
          "December, solstice time", 12,
          "The TLD's name for December. It gives no literal translation. McKennan's Upper Tanana December moon was "
          "the 'hook-game moon', and the Middle Tanana lexicon records sex, the 'hook used in the winter solstice "
          "guessing game' (MT lexicon l. 26097); whether nach'ehjedh names that game is a question for speakers.",
          [], "the hook-game moon: gatherings and games", "winter", "circle",
          [("The moon of the winter solstice. In this app the solstice always falls in this moon.",
            "Sky Gheldzeey rule"),
           ("The TLD calls the winter solstice saa dzé'edeex de', 'when the sun divides'.", ld("solstice (winter)"))],
          src=ld("December")),
    _moon("s05", "saa xts'i'indeex de'", "January", "January (the TLD gives no literal translation)", "January", 1,
          "The TLD's name for January. It gives no literal translation; saa is 'sun, month', and the form is "
          "built like saa dzé'edeex de' 'when the sun divides' (the winter solstice) and the TLD's July name.", [],
          "the sun returns", "winter", "three_figures", [], src=ld("January")),
    _moon("s06", "łdíikeey [s]ăa'", "second month", "February (perhaps 'second month')", "February", 2,
          "The TLD's name for February. It gives no literal translation; łdíikeyh is 'two' (TLD 'two'), so the "
          "name may mean 'second month'. That reading is the app's guess.", [], "days grow longer", "winter",
          "figure_a", [], src=ld("February")),
    _moon("s07", "Ch'e[sh]ăan' [S]ăa'", "eagle", "eagle month", "March", 3,
          "The TLD's name for March. ch'es̲h̲ăan' 'golden eagle' (TLD 'eagle'). McKennan's Upper Tanana eagle moon "
          "is March too.", [], "the eagle moon, for cold winds", "spring", "figure_b", [], src=ld("March")),
    _moon("s08", "Ch'etthaayh [S]ăa'", "red-tailed hawk", "red-tailed hawk month", "April", 4,
          "The TLD's name for April. ch'etthaayh 'red-tailed hawk' (TLD 'hawk'). McKennan's Upper Tanana hawk moon "
          "is April too; Middle Tanana ch'etthaa zaa' 'buteo hawk month' (MT lexicon l. 22650).", [],
          "the hawk moon", "spring", "figure_c", [], src=ld("April")),
    _moon("s09", "Ch'egaay [S]ăa'", "baby animals", "baby animal month", "May", 5,
          "The TLD's name for May.", [], "the snow softens by day and freezes at night", "spring", "figure_d", [],
          src=ld("May")),
    _moon("s10", "wunenh ch'et'ą̆ą' ne[sh]eegh", "leaves grow", "the month the leaves grow", "June", 6,
          "The TLD's name for June. ch'et'ą̆ą' 'leaf' (TLD 'leaf').", [], "young animals are born", "summer",
          "summer_sled", [], src=ld("June")),
    _moon("s11", "saa dze'edeex dé'", "sun divides", "when the sun divides", "July", 7,
          "The TLD's name for July. Its winter solstice is nearly the same phrase, saa dzé'edeex de' 'when the sun "
          "divides' (TLD 'solstice (winter)'); the two differ only in where the tone is marked.", [],
          "the animals grow new coats; moose come down from the hills", "summer", "figure_e",
          [("Above the Volkmar River there were few salmon, and whitefish were the summer fish.", "Smith 2020 p. 71"),
           ("McKennan was told that Upper Tanana fishing was \"largely confined to the single month of July\".",
            "Haynes and Simeone 2007 p. 31")], src=ld("July")),
    _moon("s12", "jêg [s]ăa'", "berries", "berry month", "August", 8,
          "The TLD has no name for August. Derived: jêg 'berry, especially blueberries' (TLD 'berry'; McRoy jaeg, "
          "p. 5) + s̲ăa' 'month', after the TLD's 'X s̲ăa'' month names. " + ZAA_HOW,
          [("jêg", ld("berry")), ("Ch'e[sh]ăan' [S]ăa'", ld("March")), ("łdíikeey [s]ăa'", ld("February"))],
          "moose fat is ready", "summer", "five_figures", [], status="derived"),
]

LEAP = _moon("leap", "wunenh ch'et'ą̆ą' delt'eł", "red leaves", "month when the leaves are red",
             "late summer to fall, when needed", 9,
             "Derived, after the TLD's September name wunenh ch'et'ą̆ą' dit-tsiig 'month when the leaves turn "
             "yellow', with delt'eł 'it is red' (TLD 'red'), after McKennan's thirteenth Upper Tanana moon, when the "
             "leaves turn red.",
             [("wunenh ch'et'ą̆ą' dit-tsiig", ld("September")), ("delt'eł", ld("red"))],
             "the leaves turn red (the 13th moon)", "fall", "forked",
             [("McKennan's Upper Tanana year had thirteen moons, the thirteenth when the leaves turn red.", MCK),
              ("Sky Gheldzeey adds it at the end of the year, before the yellow-leaves moon, in any year in which "
               "thirteen moons fall between one solstice moon and the next. That placement is the app's.",
               "Sky Gheldzeey rule")],
             status="derived")

BY_KEY = {m["key"]: m for m in MOONS + [LEAP]}
COMMON_ORDER = [m["key"] for m in MOONS]
LEAP_AFTER = len(COMMON_ORDER)      # the leap moon ends the year
LEAP_ORDER = COMMON_ORDER[:LEAP_AFTER] + ["leap"] + COMMON_ORDER[LEAP_AFTER:]
SOLSTICE_KEY = "s04"    # wunenh nach'ehjedh, December
SPRING_KEY = "s07"      # Ch'es̲h̲ăan' S̲ăa', the March moon (plays Nisan under the Hebrew rules)
WARM = {"s10", "s11", "s12", "s01"}     # the four warm moons of the rock-art pairing (decoration)

# ------------------------------------------------------------------------------------------------ days
# Days of the week, Monday first. Neither source has day names. All seven are derived: Monday to Friday follow the
# Lower Tanana pattern 'second day' to 'fifth day' (LTDD p. 164), with the TLD's numerals and dzeen 'day'.
_DAYS_HOW = "dzeen 'day' (TLD 'day'; McRoy dzen, p. 7)"
WEEKDAYS = [
    dict(n=1, eng="Monday", **W("ts'éhłêg dzeen", "first day", "", "derived",
         "ts'éhłêg 'one' (TLD 'one (number)') + " + _DAYS_HOW + ", to match the numbered days that follow. Lower "
         "Tanana calls Monday dranh tl'oghenh 'the following day', which has no match in the sources. The least "
         "certain of the day names.")),
    dict(n=2, eng="Tuesday", **W("łdíikeyh dzeen", "second day", "", "derived",
         "Lower Tanana notix drana 'second day'. łdíikeyh 'two' (TLD 'two') + " + _DAYS_HOW + ".")),
    dict(n=3, eng="Wednesday", **W("taag dzeen", "third day", "", "derived",
         "Lower Tanana tox drana. taag 'three' (TLD 'three') + " + _DAYS_HOW + ".")),
    dict(n=4, eng="Thursday", **W("den dzeen", "fourth day", "", "derived",
         "Lower Tanana deneyh drana. den 'four' (TLD 'four'; McRoy daen, p. 16) + " + _DAYS_HOW + ".")),
    dict(n=5, eng="Friday", **W("áłts'ę̂y dzeen", "fifth day", "", "derived",
         "Lower Tanana oɬts'ena drana 'the fifth day'. áłts'ę̂y 'five' (TLD 'five'; McRoy ałts'ąęy, p. 16) + "
         + _DAYS_HOW + ".")),
    dict(n=6, eng="Saturday", **W("dzeen ts'į' dzeen", "Saturday", "", "derived",
         "Middle Tanana dzeenh ts'ę' dzeen 'Saturday' (MT lexicon l. 7411) with Tanacross dzeen 'day' (TLD). "
         "ts'į' 'toward' is in the TLD's examples (Dihthâad ts'į' 'to Mansfield', TLD 'maybe'; xeł ts'į' 'toward "
         "evening', TLD 'evening'), where it may carry a tone mark.")),
    dict(n=7, eng="Sunday", **W("dzeenyiit", "Sunday, holiday ('inside day')", "", "derived",
         "Lower Tanana dranhyit, Middle Tanana dzeenyiit 'Sunday, holiday', lit. 'inside day'. Tanacross dzeen "
         "'day' (TLD) with the Middle Tanana postposition -yiit 'inside' (MT lexicon l. 25129); the TLD's 'inside' "
         "entry only says 'see in'.")),
]

# ----------------------------------------------------------------------------------------------- moon
# The TLD gives three phase words; each is used for the phases on its side of the month.
_WAX = W("gheldzeey na'ít-'ąą", "waxing moon (first quarter)", ld("moon"))
_WANE = W("gheldzeey nâa'at-'ąą", "waning moon (last quarter)", ld("moon"))
MOON_WORDS = dict(
    moon=W("gheldzeey", "moon", ld("moon")),
    moon_mcroy=W("gheldzey", "moon (McRoy's spelling)", mc(6)),
    sun_month=W("saa", "sun; month", ld("month")),
    month=W("[s]ăa'", "month (possessed form, in month names)", ld("February")),
    moonlight=W("ch'aldzeey", "moonlight", ld("moonlight")),
    new=W("", "new moon: no moon seen"),
    waxing=_WAX,
    half=_WAX,
    waxing_gibbous=_WAX,
    full=W("gheldzeey k'énél[sh]ąą'", "full moon", ld("moon")),
    waning_gibbous=_WANE,
    last_half=_WANE,
    waning_crescent=_WANE,
    belly=W("stsaal'", "my belly: a crescent moon lying on its back, a sign of good luck (Larry Jonathan, in "
            "Cannon 2021 p. 340)", mc(8)),
)

SUN_WORDS = dict(
    sun=W("saa", "sun", ld("sun")),
    today=W("dzeen", "day", ld("day")),
    morning=W("k'áhmén'", "morning", ld("morning")),
    noon=W("dzentaatł'aed", "noon", mc(7)),
    evening=W("xeł tah", "evening", ld("evening")),
    night=W("teddh", "night", ld("night")),
    sky=W("shyaa", "sky", mc(6)),
    star=W("sén'", "star", ld("star")),
    sunny=W("xesadin'ąą", "it is sunny", ld("sun")),
    sunrise=W("xasaaghin'ąą", "sunrise", ld("sun")),
    sunset=W("nasaghin'ąą", "sunset", ld("sun")),
    sundog=W("saa dintl'ak'eddh kón' déhken'", "sundog", ld("sun")),
    solstice=W("saa dzé'edeex de'", "winter solstice", ld("solstice (winter)"), lit="when the sun divides"),
    eclipse=W("tadasaaghin'ąą", "eclipse of the sun", ld("eclipse (solar)"), lit="the sun came up the wrong way"),
)

# --------------------------------------------------------------------------------------------- seasons
SEASONS = {
    "fall": W("nox[ł]uu", "fall", ld("fall (season)")),
    "winter": W("xey", "winter", ld("winter")),
    "midwinter": W("xey taatl'ed", "mid-winter", ld("winter")),
    "spring": W("saa ndeeth", "early spring: the days grow warmer but the snow has not begun to melt",
                ld("spring (season)")),
    "late_spring": W("dę̂y", "spring: the time of active snow melt", ld("spring (season)")),
    "summer": W("sheen", "summer", ld("summer")),
}
# Other season words: the TLD's 'falltime' and mid-summer, and McRoy's season words for comparison (McRoy 1973
# p. 7). McRoy glosses saandidz' 'spring'; the TLD has saandîidz 'middle of the summer'.
SEASONS_MCROY = dict(
    falltime=W("nén' tenh k'ĕdz'", "falltime", ld("fall (season)")),
    midsummer=W("saandîidz", "middle of the summer", ld("summer")),
    fall=W("nąęį' taek'aedz'", "fall (McRoy)", mc(7)),
    winter=W("xaey", "winter (McRoy)", mc(7)),
    spring=W("saandidz'", "spring (McRoy)", mc(7)),
    summer=W("shen", "summer (McRoy)", mc(7)),
)

# ------------------------------------------------------------------------------------------ weather and sky
SKY_WORDS = dict(
    star=W("sén'", "star", ld("star")),
    falling_star=W("sén' tsáan'", "falling star", ld("star")),
    big_dipper=W("k'eltah", "the Big Dipper, used to tell time", ld("Big Dipper")),
    aurora=W("yadíimeey", "northern lights", ld("northern lights")),
    rainbow=W("saamííł", "rainbow", ld("rainbow")),
    sky=W("shyaa", "sky", mc(6)),
    cloud=W("k'oth", "cloud", ld("cloud")),
    rain=W("chąą", "rain", ld("rain")),
    thunder=W("nahtên", "thunder", ld("thunder")),
    lightning=W("nahtên kónn'", "lightning", ld("lightning"), lit="thunder fire"),
    frost=W("sóx", "frost", ld("frost")),
    hail=W("ch'in[ł]uut", "hail (also unripe blueberries)", ld("hail")),
    ice=W("łuut", "ice", ld("ice")),
    crust=W("xłuu", "ice crust on snow", ld("snow")),
    snow=W("[sh]étth", "snow (on the ground)", ld("snow")),
)

# Harvest and travel gear (McRoy 1973 pp. 14-15), shown on the Subsistence page.
HARVEST_WORDS = dict(
    snare=W("gaał", "snare", mc(14)),
    caribou_snare=W("mił", "caribou snare", mc(14)),
    fence=W("[th]aek", "fence", mc(15)),
    fishnet=W("tehmił", "fishnet", mc(14)),
    fish_trap=W("tedh'aan", "fish trap", mc(14)),
    dipnet=W("aeth", "dipnet", mc(14)),
    fishing_place=W("k'ae[dh]", "fishing place", mc(14)),
    drying_rack=W("dahdzaeł", "drying rack", mc(14)),
    cache=W("dahtsaa", "cache", mc(14)),
    dry_fish=W("ma'", "dry fish", mc(15)),
    meat=W("shi'", "meat", mc(15)),
    arrow=W("taes", "arrow", mc(14)),
    sled=W("xaetł", "sled", mc(14)),
    toboggan=W("maeth", "toboggan", mc(15)),
    snowshoes=W("ae[y]", "snowshoes", mc(15)),
    canoe=W("k'ints'ae[y]", "canoe", mc(14)),
)

# Plants, berries and medicines (Tanacross Learners' Dictionary), shown on the Subsistence page.
PLANT_WORDS = dict(
    berry=W("jêg", "berry", ld("berry")),
    blueberry=W("nit-[s]įį'", "ripe blueberries", ld("blueberry")),
    blueberry_green=W("ch'in[ł]uut", "unripe blueberries", ld("blueberry")),
    lowbush_cranberry=W("ntl'ét", "low bush cranberry", ld("cranberry")),
    highbush_cranberry=W("tsaanttheetl", "high bush cranberry", ld("cranberry")),
    crowberry=W("naht'êez", "crowberry", ld("crowberry")),
    currant=W("daníhdûuy", "red currant", ld("currant")),
    nagoonberry=W("naa[x]ęy jêg", "nagoonberry", ld("nagoonberry")),
    raspberry=W("danch'ŏg'", "raspberry", ld("raspberry")),
    salmonberry=W("nkáatl", "salmonberry", ld("salmonberry")),
    silverberry=W("nihmá'", "silverberry", ld("silverberry")),
    bearberry=W("dendéyh", "bearberry", ld("bearberry")),
    rose=W("xos t'ą̆ą'", "wild rose", ld("rose (wild rose)"), lit="thorn leaf"),
    rosehip=W("nchųųth", "rosehip", ld("rosehip")),
    indian_potato=W("tsaath", "Indian potato", ld("Indian potato")),
    rhubarb=W("gų́uth", "wild rhubarb; fireweed", ld("rhubarb (wild)")),
    labrador_tea=W("ch'elaak'ę́y'", "Labrador tea", ld("Labrador tea")),
    wormwood=W("tthiiměnn'", "wormwood", ld("wormwood")),
    mushroom=W("ch'enę̌yy'", "mushroom", ld("mushroom")),
    yellow_mushroom=W("łuudh nĕyy'", "yellow mushroom", ld("mushroom")),
    moss=W("dlaat", "moss", ld("moss")),
    caribou_moss=W("ch'in[sh]ŭ'", "caribou moss", ld("caribou moss")),
    grass=W("tl'ox", "grass", ld("grass")),
    goose_grass=W("taagúuth", "goose grass", ld("goose grass")),
    plants=W("ne[sh]eegh", "plants", ld("plant")),
    water_plants=W("tuu [sh]íi né[sh]eegh", "water plants", ld("water plants")),
    medicine=W("ch'óndéyh", "medicine", ld("medicine")),
    root_digger=W("chin[x]os", "root digger", ld("root digger")),
)

# Trees, wood, bark and other materials (Tanacross Learners' Dictionary), shown on the Subsistence page.
MATERIAL_WORDS = dict(
    birch=W("k'įį", "birch", ld("birch")),
    birch_sap=W("k'įįł", "birch sap", ld("sap (birch)")),
    catkins=W("dah[sh]ú'", "birch catkins", ld("birch")),
    spruce=W("ts'ôgh", "spruce", ld("spruce")),
    white_spruce=W("ts'ôgh tl'eg", "white spruce, young straight spruce", ld("spruce")),
    black_spruce=W("taatthaayh", "black spruce", ld("spruce")),
    boughs=W("éł", "spruce boughs", ld("spruce")),
    cottonwood=W("t'áath", "cottonwood, aspen, poplar", ld("cottonwood")),
    alder=W("k'ets", "alder", ld("alder")),
    willow=W("k'ę́y'", "willow", ld("willow")),
    pussy_willow=W("dahłiigaay", "pussy willow", ld("pussy willow")),
    mountain_willow=W("łuudh", "mountain willow", ld("mountain willow")),
    firewood=W("tsets", "firewood; wood", ld("firewood")),
    gum=W("dzéex", "spruce gum, pitch", ld("gum (pitch)")),
    bark=W("ch'elaats'eyh", "tree bark; peeled birch bark", ld("bark (of tree)")),
    outer_bark=W("ch'elaht'ûudz", "outer bark", ld("bark (of tree)")),
    spruce_roots=W("xeyh", "spruce roots", ld("roots")),
    willow_roots=W("k'ę́y [x]êyy'", "willow roots", ld("roots")),
    birch_basket=W("k'įį tth'áak", "birch bark basket", ld("basket")),
    woven_basket=W("tth'áak ét-tl'uun", "woven basket", ld("basket")),
    baby_basket=W("k'įį tth'áatl", "baby basket (birch bark)", ld("baby basket")),
    cellar=W("tsaak'ée", "underground cache, cellar", ld("cellar (underground cache)")),
    egg=W("ch'e[x]ěez'", "egg", ld("egg")),
    ochre=W("tseyh", "red ochre", ld("ochre")),
    obsidian=W("mehts'eyh", "obsidian", ld("obsidian")),
    copper=W("ttheetsą́ą'", "copper", ld("copper")),
)


# Animals named in the subsistence notes (McRoy 1973 pp. 1-3).
ANIMAL_WORDS = dict(
    bull_moose=W("daendig", "bull moose", mc(1)),
    bull_moose2=W("ninchun", "bull moose", mc(1)),
    cow_moose=W("daeshyaaz", "cow moose", mc(1)),
    caribou=W("wudze[y]", "caribou", mc(1)),
    bear=W("shos", "bear", mc(1)),
    lynx=W("niduy", "lynx", mc(1)),
    muskrat=W("dzae[n]", "muskrat", mc(1)),
    rabbit=W("ga", "rabbit", mc(1)),
    fish=W("ług", "fish", mc(2)),
    pike=W("uljaadh", "pike", mc(2)),
    swan=W("taagos", "swan", mc(2)),
    duck=W("daets'aen", "duck", mc(2)),
    goose=W("xa", "goose", mc(2)),
    ptarmigan=W("k'etma", "ptarmigan", mc(3)),
    spruce_grouse=W("dae[y]", "spruce grouse", mc(3)),
    raven=W("taatsąą'", "raven", mc(3)),
)

# Tanacross words written in the ethnographies (their authors' spellings).
CULTURE_WORDS = dict(
    give_away_song=W("xtiit ch'itiik", "the 'give away song', the potlatch song sung over the gifts",
                     "Simeone 1990 p. 229"),
    drum=W("Ch'elxal", "the drum: moose skin on a birch frame", "Simeone 1990 p. 220"),
    drum_mcroy=W("elxael", "drum", mc(15)),
    drum_tld=W("ch'el[x]ĕl", "drum", ld("drum"), lit="that which is struck"),
    dance=W("ch'edzes", "a dance", ld("dance")),
    njii=W("njii", "evil or hostile power, something forbidden because it is dangerous", "Simeone 1998 p. 118"),
    salt_lick=W("Ch'entaaga", "a place where all the animals go for salt (Kenny Thomas)",
                "Haynes and Simeone 2007 p. 33"),
    dihthaad=W("Dihthâad", "'deep creek', the old site on Fish Creek below Mansfield village",
               "Haynes and Simeone 2007 p. 28"),
    cosmology=W("Ch'eghwtsen'", "the Dene belief system, in Tanacross", "Smith 2020 p. 72"),
)

# Church words in the TLD (and McRoy's one church word).
CHURCH_WORDS = dict(
    bell=W("delttheel", "bell", ld("bell")),
    bell_mcroy=W("delthel", "bell (McRoy)", mc(12)),
    cross=W("jeliis", "religious cross", ld("cross")),
    prayed=W("xexnindeyh", "he or she prayed", ld("pray")),
)

# ------------------------------------------------------------------------------------------ the alphabet
# Letters as McRoy writes them, each with a word from McRoy (page given). The sound notes are short summaries in
# the app's own words, after the Lower and Middle Tanana notes in the sibling apps; they are not McRoy's.
ALPHABET = [
    ("a", "ga", "rabbit", 1, "short a, as in 'father'"),
    ("aa", "saa", "sun", 6, "long a: a doubled vowel is long"),
    ("ae", "daen", "four", 16, "McRoy's ae, probably the vowel of 'cat'"),
    ("ąą", "ch'aet'ąą'", "leaves", 5, "nasal vowel: the hook marks a nasal vowel"),
    ("e", "shen", "summer", 7, "a short vowel, as in 'bet'"),
    ("i", "niduy", "lynx", 1, "short i"),
    ("o", "shos", "bear", 1, "as in 'caught'"),
    ("u", "tud", "bald eagle", 3, "as in 'boot'"),
    ("'", "ma'", "dry fish", 15, "glottal stop, the catch in 'uh-oh'"),
    ("ch", "ninchun", "bull moose", 1, "as in 'church'"),
    ("ch'", "ch'aet'ąą'", "leaves", 5, "ch with a glottal catch"),
    ("d", "daen", "four", 16, "unaspirated, like the t in 'star'"),
    ("dh", "uljaadh", "pike", 2, "as th in 'the'"),
    ("dl", "dlaat", "moss", 5, "the d + l of 'we'd like'"),
    ("dz", "dzen", "day", 7, "as dz in 'adze'"),
    ("g", "jaeg", "blueberries", 5, "unaspirated g"),
    ("gh", "gheldzey", "moon", 6, "a voiced, gargled sound at the back of the mouth"),
    ("h", "haen", "creek", 7, "as in 'half'"),
    ("j", "jiz", "camp robber", 3, "as in 'judge'"),
    ("k", "kon'", "fire, matches", 7, "aspirated k"),
    ("k'", "k'oth", "cloud", 6, "k with a glottal catch"),
    ("l", "ldikeh", "two", 16, "as in 'leaf'"),
    ("ł", "łut", "ice", 6, "a breathy, voiceless l"),
    ("m", "maeth", "toboggan", 15, "as in 'moon'"),
    ("n", "ninchun", "bull moose", 1, "as in English"),
    ("s", "saa", "sun", 6, "as in 'sea'"),
    ("sh", "shen", "summer", 7, "as in 'sharp'"),
    ("t", "taag", "three", 16, "aspirated t"),
    ("t'", "t'aath", "cottonwood", 5, "t with a glottal catch"),
    ("th", "thaa[y]", "sand", 6, "as th in 'think'"),
    ("tł'", "tł'ox", "grass", 5, "t that ends as ł, with a glottal catch"),
    ("ts", "tsaath", "edible root", 6, "as ts in 'cats'"),
    ("ts'", "ts'it", "porcupine", 1, "ts with a glottal catch"),
    ("x", "xaey", "winter", 7, "a rasping sound at the back of the mouth"),
    ("xw", "xwgex", "snow bunting", 4, "x with rounded lips"),
    ("y", "niduy", "lynx", 1, "as in 'you'"),
    ("z", "daeshyaaz", "cow moose", 1, "as in 'zoo'"),
]
ALPHABET = [(a, u(ex), g, p, n) for a, ex, g, p, n in ALPHABET]


def all_words() -> list[dict]:
    """Every word dict in this module (moons, days, moon, sun, season, sky, harvest, animal, plant, material and culture words)."""
    out = []
    for m in MOONS + [LEAP]:
        out.append(dict(tc=m["tc"], gloss=f"{m['greg']}: {m['lit']}", src=m["src"], status=m["status"],
                        how=m["how"], lit=None, reading=m["reading"]))
    out += WEEKDAYS + list(MOON_WORDS.values()) + list(SUN_WORDS.values()) + list(SEASONS.values())
    out += list(SEASONS_MCROY.values()) + list(CHURCH_WORDS.values())
    out += list(SKY_WORDS.values()) + list(HARVEST_WORDS.values()) + list(ANIMAL_WORDS.values())
    out += list(PLANT_WORDS.values()) + list(MATERIAL_WORDS.values())
    out += list(CULTURE_WORDS.values())
    return [w for w in out if w["tc"]]


def unique_words() -> list[dict]:
    seen, out = set(), []
    for w in all_words():
        k = (w["tc"], w["gloss"])
        if k not in seen:
            seen.add(k)
            out.append(w)
    return out


def all_strings() -> list[str]:
    """Every Tanacross string in this module (used by the spelling checks in the tests)."""
    return [w["tc"] for w in all_words()] + [a[1] for a in ALPHABET]


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def moon(key: str) -> dict:
    return BY_KEY[key]


def order(leap: bool) -> list:
    return list(LEAP_ORDER if leap else COMMON_ORDER)


def gloss(m: dict) -> str:
    """The literal translation in quotes, or the app's short label."""
    return f"'{m['lit']}'" if m.get("lit") else m["short"]


# The attested pieces of every composed or derived form, with their sources (each piece rests on a written form).
PARTS = {m["tc"]: m["parts"] for m in MOONS + [LEAP]}
PARTS.update({
    WEEKDAYS[0]["tc"]: [("ts'éhłêg", ld("one (number)")), ("dzeen", ld("day"))],
    WEEKDAYS[1]["tc"]: [("łdíikeyh", ld("two")), ("dzeen", ld("day"))],
    WEEKDAYS[2]["tc"]: [("taag", ld("three")), ("dzeen", ld("day"))],
    WEEKDAYS[3]["tc"]: [("den", ld("four")), ("dzeen", ld("day"))],
    WEEKDAYS[4]["tc"]: [("áłts'ę̂y", ld("five")), ("ałts'ąęy", mc(16)), ("dzeen", ld("day"))],
    WEEKDAYS[5]["tc"]: [("dzeen", ld("day")), ("ts'į'", ld("maybe") + "; " + ld("evening")), ("dzeenh ts'ę' dzeen", "MT lexicon l. 7411")],
    WEEKDAYS[6]["tc"]: [("dzeen", ld("day")), ("-yiit", "MT lexicon l. 25129")],
})
PARTS = {k: [(u(a), b) for a, b in v] for k, v in PARTS.items()}


# Sky Moons starts the week on Sunday: Day 1 is Sunday and Day 7 is Saturday. The list above is written Monday
# first, as the sources count; each name stays with its own weekday, and only the order and numbers change.
WEEKDAYS = [WEEKDAYS[6]] + WEEKDAYS[:6]
for _n, _w in enumerate(WEEKDAYS, 1):
    _w["n"] = _n
