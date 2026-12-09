# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Lower Tanana Dene words used by Sky Dodetili, with their sources.

Every Lower Tanana form here is copied from the Lower Tanana Dene Dictionary (LTDD): James Kari, compiler and
editor, Alaska Native Language Center, University of Alaska Fairbanks, 2024. ``page`` is the printed page number
of the LTDD (the PDF page is 52 higher). English glosses in single quotes are the LTDD's literal translations;
where the LTDD gives no literal translation, ``lit`` is None and the English is the app's own short label.

Spelling follows the LTDD practical orthography (section 4 of its introduction):
  * the straight apostrophe ' marks a glottal stop or a glottalized consonant (never a curly quote);
  * the "looped l" ɬ (U+026C) is the voiceless lateral fricative (the LTDD uses it rather than ł);
  * w is a vowel (as in English "book"); x is the back fricative (some publications write kh);
  * a hook under a vowel with an acute accent (ą́, ų́) marks the high-rising negative/intensifying tone.
Dialect labels as in the LTDD: MN Minto-Nenana (the default form), C Chena, T Toklat-Bearpaw.
"""
from __future__ import annotations

import unicodedata

SOURCE = "Lower Tanana Dene Dictionary (Kari 2024)"
SOURCE_SHORT = "LTDD"

# ----------------------------------------------------------------------------------------------- moons
# Order of a common year: twelve moons, beginning with the moon of the winter solstice. In a leap year the
# eagles-return moon (LEAP) is placed after moon 3, where the Hebrew calendar puts its second Adar.
# Fields: key, lt (main form), short (English label on the wheel), lit (LTDD literal translation or None),
# greg (the LTDD's English month gloss), page (LTDD page), alt (other attested names: (form, gloss, page)),
# season (key into SEASONS), motif (rock-art motif key; decoration only), notes ((text, citation), ...).
MOONS = [
    dict(key="m01", lt="tanasro'iltayhde", short="sun goes into the water",
         lit="sun is carried back into water", greg="December, winter solstice", page=345,
         alt=[("tach'enatht'onh", "December, lit. 'sun has moved under water'", 54)],
         season="midwinter", motif="circle",
         notes=[("The moon of the winter solstice, when the low sun is said to go back into the water.",
                 "LTDD pp. 54, 345-346"),
                ("The short days were for storytelling: for two months they would tell about the ancient times.",
                 "PJ86, LTDD p. 309")]),
    dict(key="m02", lt="niɬdrasrodedax de", short="sun divides the days",
         lit="when the sun divides the days", greg="winter solstice, January", page=507,
         alt=[("niɬdrana srodedax de", "January, lit. 'when the sun divides'", 107)],
         season="midwinter", motif="three_figures",
         notes=[("The turn of the year: the sun divides the days, and they begin to lengthen.",
                 "LTDD pp. 107, 163, 507")]),
    dict(key="m03", lt="dega' nosro'uthdenik", short="sun comes back up",
         lit="when the sun comes back up", greg="February", page=116,
         alt=[("tok'adi nena'", "February, lit. 'bald eagle month'", 355)],
         season="winter", motif="figure_a",
         notes=[("Also glossed 'sun is obtained again'. Its other name, tok'adi nena', is the bald eagle month.",
                 "LTDD pp. 116, 355, 507")]),
    dict(key="m04", lt="benenh noxwdetiyi", short="the snow crusts",
         lit="month it crusts", greg="March", page=348, alt=[],
         season="early_spring", motif="figure_b",
         notes=[("Early spring, sronot, is glossed 'early spring (March)'.", "LTDD pp. 331, 507"),
                ]),
    dict(key="m05", lt="benenh noch'endet'wghi", short="birds fly back",
         lit="month birds fly back", greg="April", page=310,
         alt=[("benenh noch'endedekde", "April, lit. 'month they fly back'", 112)],
         season="early_spring", motif="figure_c",
         notes=[("The return of the migratory birds.", "LTDD pp. 112, 310, 383")]),
    dict(key="m06", lt="benenh totr'iyhtr'elyayhde", short="canoes into the water",
         lit="month we put canoes in the water", greg="May", page=413, alt=[],
         season="late_spring", motif="figure_d",
         notes=[("Breakup: dęy' is 'late spring (season), breakup'.", "LTDD p. 123"),
                ]),
    dict(key="m07", lt="benenh ch'edeghasrde", short="birds sit on their nests",
         lit=None, greg="June", page=200,
         alt=[("benenh ch'edeghazri", "June", 200),
              ("benenh ch'edegoyi", "June (May-June), lit. 'month of birthing'", 184)],
         season="summer", motif="summer_sled",
         notes=[("The name comes from the verb ch'edeghasr 'it is nesting on eggs'; grass is growing in June.",
                 "LTDD p. 200")]),
    dict(key="m08", lt="benenh noch'edeleghi", short="fish come back",
         lit="month fish come back", greg="July", page=273,
         alt=[("gath nagha'", "July, lit. 'king salmon-eye'", 179), ("gath sro'", "July, lit. 'king salmon-sun'", 179)],
         season="summer", motif="figure_e",
         notes=[
                ("In July there is a lot of fireweed.", "LTDD p. 455")]),
    dict(key="m09", lt="nothdlaghi nagha'", short="the late salmon",
         lit=None, greg="August-September", page=273,
         alt=[("nothdlaghi nodelexde", "August-September", 273)],
         season="late_summer", motif="five_figures",
         notes=[("nothdlaghi, lit. 'ones that swim back', is the final fall run of chum and coho salmon. "
                 "nagha' means 'eye' and also 'month'.", "LTDD pp. 273, 303")]),
    dict(key="m10", lt="nuchuni nagha'", short="bull moose",
         lit="bull moose month", greg="September (also given as October)", page=303,
         alt=[], season="fall", motif="raven_box",
         notes=[("The north wind dries the bull moose's horns.", "ST2009, LTDD p. 91"),
                ]),
    dict(key="m11", lt="benenh nosrextelyayi", short="the hook goes round",
         lit="month hook is carried around", greg="October, November", page=503, alt=[],
         season="fall", motif="winter_sled",
         notes=[("For Halloween our grandmothers would dangle a hook among them.", "PJ91-2, LTDD p. 503"),
                ]),
    dict(key="m12", lt="benenh notr'exwlniyi", short="telling stories",
         lit="month of telling", greg="December (stories were told in November and December)", page=309,
         alt=[("xeyenenh noxwlnegi", "December", 309)],
         season="winter", motif="yaachox",
         notes=[("In November and December, for two months, they would put time aside for stories.", "LTDD pp. 53, 308"),
                ("The information-words in the darkness were highly important.", "EF83, LTDD p. 308")]),
]

LEAP = dict(key="leap", lt="ch'eyona' nondedekdenh", short="bald eagles fly back",
            lit="when bald eagles fly back", greg="February, March", page=112,
            alt=[("tok'adi nondedekde", "February, March, lit. 'when bald eagles fly back'", 112)],
            season="early_spring", motif="forked",
            notes=[("The leap moon. It is added in years 3, 6, 8, 11, 14, 17 and 19 of the 19-year cycle, "
                    "where the Hebrew calendar adds its second Adar.", "Sky Dodetili rule"),
                   ("\"we start moving after the eagles fly back (March)\"", "PJ86, LTDD p. 112")])

BY_KEY = {m["key"]: m for m in MOONS + [LEAP]}
COMMON_ORDER = [m["key"] for m in MOONS]
LEAP_AFTER = 3          # the leap moon follows the third moon
LEAP_ORDER = COMMON_ORDER[:LEAP_AFTER] + ["leap"] + COMMON_ORDER[LEAP_AFTER:]
NISAN_INDEX = 3         # 0-based position of moon 4 (benenh noxwdetiyi) in a common year: the Nisan moon

# ------------------------------------------------------------------------------------------------ days
# Days of the week, Monday first. Tuesday to Friday are 'second day' to 'fifth day' in Lower Tanana
# (Krauss 1974, via LTDD p. 164); Monday is 'the following day' and Sunday is 'Sunday, holiday'.
WEEKDAYS = [
    dict(n=1, lt="dranh tl'oghenh", lit="the following day", eng="Monday", page=396),
    dict(n=2, lt="notix drana", lit="second day", eng="Tuesday", page=353),
    dict(n=3, lt="tox drana", lit=None, eng="Wednesday", page=164),
    dict(n=4, lt="deneyh drana", lit=None, eng="Thursday", page=121),
    dict(n=5, lt="oɬts'ena drana", lit="the fifth day", eng="Friday", page=432),
    dict(n=6, lt="dranh tr'edranh", lit=None, eng="Saturday", page=164),
    dict(n=7, lt="dranhyit", lit=None, eng="Sunday, holiday", page=164),
]

# ----------------------------------------------------------------------------------------------- moon
MOON_WORDS = dict(
    moon=("tetth zro'", "moon, lit. 'night sun'", 351),
    moon_alt=("doɬt'oli", "moon, lit. 'burning object moving along'", 378),
    new=("nonegheltth'et", "there is a new moon", 455),
    crescent=("noch'edit'onh", "narrow moon", 55),
    half=("sro ch'enghon'", "half moon", 210),
    full=("tetth zro' k'ananaleyonh", "the moon is full", 351),
    dark=("ch'enenh toteget", "period with no moon, lit. 'between (named) months'", 310),
    light=("ch'oldrayh", "moonlight", 165),
    rose=("tetth zro' xotnoldray'", "the moon rose, came out", 165),
    month=("sro, -zro'", "sun, moon, month", 507),
    month_span=("srode", "span of one month", 507),
    during=("P+nenh", "during the month of P (the benenh of many month names)", 310),
)

SUN_WORDS = dict(
    sun=("dranh zro'", "sun", 507),
    solstice=("tanosrodedak de", "winter solstice", 107),
    midnight_sun=("sro tetth nidret xulanh", "there is midnight sun", 328),
    noon=("dranidret", "midday", 328),
    today=("drana", "today", 164),
    calendar=("bek'et dranh dodetili", "calendar, lit. 'on it days are counted'", 362),
    calendar_164=("bek'et dranh dodetili", "calendar, lit. 'on it stick is moving'", 164),
)

# --------------------------------------------------------------------------------------------- seasons
SEASONS = {
    "midwinter": dict(lt="xwyh xwnidret", eng="midwinter", page=220),
    "winter": dict(lt="xwyh", eng="winter", page=220),
    "early_spring": dict(lt="sronot", eng="early spring", page=331),
    "late_spring": dict(lt="dęy'", eng="late spring, breakup", page=123),
    "summer": dict(lt="sanh", eng="summer", page=496),
    "late_summer": dict(lt="sanh tl'oghots'en'", eng="late summer", page=396),
    "fall": dict(lt="xwyhts'en'", eng="fall, autumn", page=220),
}

# ------------------------------------------------------------------------------------------ the alphabet
# The LTDD alphabet in its own order (Table I-T3, pp. xxxiv-xxxv), each letter with the example word that
# table gives. The sound notes are short summaries, in the app's own words, of section 4 (by Siri G. Tuttle).
ALPHABET = [
    ("a", "sanh", "summer", "as the a in 'dad'"),
    ("ą́", "netl-'ilą́", "I didn't see it", "nasal a with the high-rising negative tone"),
    ("e", "ɬet", "smoke", "a short, weak vowel: as in 'sofa', 'bet' or 'bit'"),
    ("ę", "ęhę'", "yes", "nasal e (rare)"),
    ("i", "desni", "I say", "as in 'machine'"),
    ("o", "oyh", "snowshoe", "as in 'caught', with rounded lips"),
    ("u", "tu", "water", "as in 'boot'"),
    ("ų́", "ixų́", "in vain", "nasal u with the high-rising tone"),
    ("w", "tthaxw", "first", "a vowel, as the oo in 'book'"),
    ("'", "se'ot", "my wife", "glottal stop, the catch in 'uh-oh'"),
    ("b", "baba", "food", "unaspirated, like b in 'book'"),
    ("m", "Menhti", "Minto", "as in 'moon' (rare)"),
    ("ch", "chonh", "rain", "as in 'church'"),
    ("ch'", "ch'wx", "quill", "ch with a glottal catch (ejective)"),
    ("d", "dena", "man", "unaspirated, like the t in 'star'"),
    ("ddh", "ddheɬ", "mountain", "the d + th of 'add the'"),
    ("dh", "ch'edheth", "skin", "as th in 'the'"),
    ("th", "thoyh", "sand", "as th in 'think'"),
    ("dl", "edli", "it's cold", "the d + l of 'we'd like'"),
    ("dr", "dranh", "day", "as dr in 'dream'"),
    ("dz", "dzenh", "muskrat", "as dz in 'adze'"),
    ("g", "gwx", "rabbit", "unaspirated, as in 'this guy'"),
    ("gh", "seghu'", "my tooth", "a voiced, gargled sound at the back of the mouth"),
    ("x", "xwx", "Canada goose", "a rasping sound at the back of the mouth (also written kh)"),
    ("h", "haɬ", "trap", "as in 'half'"),
    ("j", "jega", "berry", "as in 'judge'"),
    ("k", "kwn'", "fire", "strongly aspirated k, often further back"),
    ("k'", "k'o'", "arrow", "k with a glottal catch"),
    ("l", "selo'", "my hand", "as in 'leaf'"),
    ("ɬ", "ɬuk'a", "salmon", "a breathy, raspy l (voiceless)"),
    ("n", "nen'", "land", "as in English"),
    ("nh", "nenh", "you", "a very quiet n, only at the end of words"),
    ("sh", "shath", "wart", "as in 'sharp' (rare)"),
    ("t", "tenh", "ice", "strongly aspirated t"),
    ("t'", "t'asr", "charcoal", "t with a glottal catch"),
    ("tl", "tlanh", "green wood", "t that ends as ɬ"),
    ("tl'", "tl'uɬ", "rope", "tl with a glottal catch"),
    ("tr", "tretr", "dry wood", "as tr in 'try'"),
    ("tr'", "tr'axa", "woman", "tr with a glottal catch"),
    ("ts", "tso'", "beaver", "as ts in 'cats', also at the start of words"),
    ("ts'", "ts'eba", "spruce", "ts with a glottal catch"),
    ("tth", "netthi'", "your head", "t + th, roughly as in 'great things'"),
    ("tth'", "tth'ok", "plate", "tth with a glottal catch"),
    ("y", "yo", "sky", "as in 'you'"),
    ("yh", "deyh", "spruce hen", "a breathy y, only at the end of roots"),
    ("z", "noghelzut", "he slid down", "as in 'zoo'"),
    ("s", "si", "I, me", "as in 'sea'"),
    ("zr", "nezrunh", "it is good", "z with the tongue drawn back (retroflex)"),
    ("sr", "srisr", "sheefish", "s with the tongue drawn back (retroflex)"),
]

SECTION_ORDER = "Ø/V ' b,m ch ch' d ddh dl dh,th dr dz g gh,x h j k k' l,ɬ n sh t t' tl tl' tr tr' ts ts' tth tth' y,s z,s zr,sr"

# Speakers and sources cited in the notes (LTDD section 3.4 and its reference list).
CITATIONS = {
    "PJ": "Peter John", "EA": "Evelyn Alexander", "EF": "Ellen Frank",
    "ST2009": "Tuttle 2009, cited in the LTDD", "Togho83": "Toghotthele Corporation 1983, cited in the LTDD",
    "MK74": "Krauss 1974, the Minto-Nenana noun dictionary",
}


def all_strings():
    """Every Lower Tanana string in this module (used by the spelling checks in the tests)."""
    out = []
    for m in MOONS + [LEAP]:
        out.append(m["lt"])
        out += [a[0] for a in m["alt"]]
    out += [w["lt"] for w in WEEKDAYS]
    out += [v[0] for v in MOON_WORDS.values()] + [v[0] for v in SUN_WORDS.values()]
    out += [s["lt"] for s in SEASONS.values()]
    out += [a[0] for a in ALPHABET] + [a[1] for a in ALPHABET]
    return out


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def moon(key: str) -> dict:
    return BY_KEY[key]


def order(leap: bool) -> list:
    return list(LEAP_ORDER if leap else COMMON_ORDER)


def gloss(m: dict) -> str:
    """The LTDD's literal translation in quotes, or the app's short label."""
    return f"'{m['lit']}'" if m.get("lit") else m["short"]


# Sky Moons starts the week on Sunday: Day 1 is Sunday and Day 7 is Saturday. The list above is written Monday
# first, as the sources count; each name stays with its own weekday, and only the order and numbers change.
WEEKDAYS = [WEEKDAYS[6]] + WEEKDAYS[:6]
for _n, _w in enumerate(WEEKDAYS, 1):
    _w["n"] = _n
