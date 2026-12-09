# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Middle Tanana Dene words used by Sky Unenh, with their sources and their standing.

Source of the Middle Tanana forms: the Middle Tanana Dene lexicon (Toolbox file MTlexicon-current-july10.lex,
version 2.3, compiled by James Kari from the Salcha and Goodpaster speakers' records; NSF award 1664455). ``line``
is the line of that file where the form is written, so that every attested form can be checked against it with
tools/check_mtlex.py. The file is not shipped with the app.

Every form carries a status:
  * "attested"  the form is written in the lexicon at the line given, with the gloss given there;
  * "composed"  a phrase made only of attested words, put together by this app (for example 'moon' + an attested
                verb form). The words are attested; the phrase is not. It needs checking with speakers;
  * "derived"   a form built by this app, where the lexicon has none, by applying the word-formation patterns of
                the Lower Tanana Dene Dictionary (Kari 2024) to attested Middle Tanana roots. ``how`` says how.
                It is a proposal only, and must be checked with speakers before it is used elsewhere.

Speaker and source codes are the lexicon's own: MBn Mertie Baggen's notes, JGn and JGa Janice Gould's 1982 notes
and recordings, NMn Nancy McRoy's 1967 Salcha notes, RMa Robert McKennan's 1962 recordings, EA Andrews 1975,
BB Bessie Barnabus, EM Eva Moffit (em49 is her text 49), AL Abraham Luke. CMC is given as the lexicon gives it.

Spelling follows the lexicon: the barred l (ł, U+0142) is the voiceless lateral (the LTDD writes ɬ for the same
sound); doubled vowels (aa, ee, ii, uu) are long; a hook under a vowel (ą, ę, į, ǫ, ų) marks nasality; the
straight apostrophe ' is the glottal stop or marks a glottalized consonant. Dialect labels: S Salcha, G Goodpaster.
"""
from __future__ import annotations

import unicodedata

SOURCE = "Middle Tanana Dene lexicon (Kari, MTlexicon-current-july10.lex, version 2.3)"
SOURCE_SHORT = "MT lexicon"

STATUS_LABEL = {"attested": "attested",
                "composed": "phrase composed by the app from attested words: check with speakers",
                "derived": "derived by the app from Lower Tanana patterns: check with speakers"}


def W(mt: str, gloss: str, line: int | None = None, who: str = "", status: str = "attested", how: str = "",
      lit: str | None = None) -> dict:
    """One word or phrase with its source."""
    return dict(mt=mt, gloss=gloss, line=line, who=who, status=status, how=how, lit=lit)


def ref(w: dict) -> str:
    """'MT lexicon l. 3765; MBn, JGn', or 'not in the lexicon'."""
    if w.get("line"):
        return f"{SOURCE_SHORT} l. {w['line']}" + (f"; {w['who']}" if w.get("who") else "")
    return "not in the lexicon"


# ----------------------------------------------------------------------------------------------- moons
# The Salcha year began in September (Andrews 1975 p. 69; Smith 2022 p. 80). Order of a common year: twelve moons
# from ninchuundeeghi. In a year of thirteen moons the lexicon's intercalary moon, ninchuun naaghe', follows the
# first moon. Fields: key, mt (main form), short (English label on the wheel), lit (the lexicon's literal
# translation, or None), greg (the lexicon's English month gloss), line, who, alt (other attested names, as W()),
# andrews (form, gloss, page as printed in Andrews 1975, read from an OCR copy, so the spelling is unreliable;
# None where the OCR copy is illegible), season, motif (rock-art motif; decoration only), notes ((text, source)).
MOONS = [
    dict(key="s01", mt="ninchuundeeghi", short="bull moose rutting", lit="bull moose rutting time",
         greg="September", line=3765, who="MBn, JGn",
         alt=[W("ninchuun zaa'", "September, lit. 'bull moose month'", 3765, "MBn, JGn"),
              W("ch'uude'iił dzeen'", "rutting season", 2085),
              W("niłka udeeyi", "moose rutting season, lit. 'they seek each other'", 4917)],
         andrews=("Ninchuundaghe", "Moose rutting time", "p. 69"), season="fall", motif="raven_box",
         notes=[("The first moon: the Salcha year began in September.", "Andrews 1975 p. 69; Smith 2022 p. 80"),
                ("ninchuun is the bull moose in fall. Salmon and moose are the two animals named in the moons.",
                 "MBn, MT lexicon l. 3757; Smith 2022 p. 82")]),
    dict(key="s02", mt="unenh taazeexdeegh", short="slush ice moves down", lit="month slush ice moves down",
         greg="October", line=26013, who="MBn, EA",
         alt=[W("unenh taanzeexdeghe", "November, lit. 'month slush ice forms'", 4948, "MBn")],
         andrews=None, season="fall", motif="winter_sled",
         notes=[("nzeex is slush ice, pellet ice; tanzeexghiideek \"the pellet ice is running\".",
                 "MT lexicon ll. 4935, 26011"),
                ("Smith 2022 gives Unenh Taanzeexdeghe 'Slush Ice Moves Downstream' for October-November. The "
                 "lexicon has two spellings with different glosses (October and November); this app uses the "
                 "October entry.", "Smith 2022 p. 80; MT lexicon ll. 4948, 26013")]),
    dict(key="s03", mt="unenh tatedetiigi", short="it starts to freeze", lit="month it starts to freeze",
         greg="October, November", line=17819, who="MBn, JGn, EA",
         alt=[W("nį' naxwdetiigi", "October, November", 17819, "MBn, JGn, EA"),
              W("unenh teedlek'idhe", "November, lit. 'month of cold'", 12822)],
         andrews=("Unentatetetaege", "Ice freezes solid", "p. 71"), season="winter", motif="yaachox",
         notes=[("unenh tadek'edhe \"the month will get cold\".", "MT lexicon l. 12803")]),
    dict(key="s04", mt="saa tsidl", short="small sun", lit="small sun",
         greg="December, solstice time", line=25765, who="MBn, EA",
         alt=[W("yeets diitl'igi dzeen", "solstice, Christmas", 20103, "em1")],
         andrews=("Saatsedl", "Little moon, short days", "p. 71"), season="winter", motif="circle",
         notes=[("The moon of the winter solstice. In this app the solstice always falls in this moon.",
                 "MT lexicon l. 25766; Sky Unenh rule"),
                ("A saying at the winter solstice: dzeen taaxde naateedhisdeyiyh \"I breathed again three times "
                 "today\".", "EM46, MT lexicon l. 25220")]),
    dict(key="s05", mt="unen saa noch'eteedlchaax", short="sun grows larger", lit="month sun starts to get larger",
         greg="January", line=25772, who="EA 1975",
         alt=[], andrews=("Unensannochtaedlerox", "Little longer days", "p. 71"), season="winter",
         motif="three_figures",
         notes=[("The lexicon writes unen here, not unenh; Smith 2022 does the same.",
                 "MT lexicon l. 25772; Smith 2022 p. 80"),
                ("unenh nadełdhaat \"this month when days are getting longer\".", "MT lexicon l. 15578")]),
    dict(key="s06", mt="ch'eyaan' zaa'", short="eagle sun", lit="eagle sun", greg="February", line=25776, who="",
         alt=[W("ch'eyaane' zaa'", "January-February, lit. 'bald eagle month, eagle moon'", 24158)],
         andrews=("Jiya...", "Eagle moon", "p. 72"), season="winter", motif="figure_a",
         notes=[("ch'eyaane' is the bald eagle.", "MT lexicon l. 24154")]),
    dict(key="s07", mt="ch'etthaa zaa'", short="hawk sun", lit="buteo hawk month", greg="February-March",
         line=22650, who="MBn, JGn, EA",
         alt=[W("unenh xuluu dedeeghe", "March, lit. 'month crusted snow forms'", 14561, "MBn, JGn, EA"),
              W("yaadhųų zaa'", "spring crust season, March, glare month (yaadhųų is snowblindness)", 6983)],
         andrews=("Jitthadza", "Hawk moon", "p. 72"), season="spring", motif="figure_b",
         notes=[("ch'etthaa is the buteo hawk, the red-tailed hawk.", "MT lexicon l. 22647"),
                ("yaadhųų zaa' na'iide'ąą \"spring crust season, March, glare month came\".",
                 "MT lexicon l. 745")]),
    dict(key="s08", mt="unenh xwluu dezeeghi", short="snow goes soft", lit="month snow becomes soft",
         greg="April", line=26007, who="EA",
         alt=[W("xaaleeghe zaa'", "April month (xaaleeghe is the Alaska whitefish)", 14156, "MBn")],
         andrews=None, season="spring", motif="figure_c",
         notes=[("xuluu is crusted snow; D+zeex is 'snow gets soft'.", "MT lexicon ll. 14559, 26005")]),
    dict(key="s09", mt="ch'et'ąą' zaa'", short="leaves come out", lit="leaves month", greg="May-June",
         line=18482, who="MBn, EA",
         alt=[W("unenh ch'et'ąą' xuudaatthiy", "May-June", 18482, "MBn, EA"),
              W("unenh tenh tedeeghe", "May, lit. 'month ice moves'", 17796, "MBn, JGn")],
         andrews=("Unench'it'aa...", "Leaves just begin to come out", "p. 73"), season="late_spring",
         motif="figure_d",
         notes=[("Breakup: tenh is ice, and the other name of this moon is 'month ice moves'.",
                 "MT lexicon ll. 17791-17797")]),
    dict(key="s10", mt="unenh ch'edegaayi", short="animals give birth", lit="month of birthing", greg="June",
         line=8062, who="JGn",
         alt=[W("unenh tagaayhdeleege", "June, lit. 'month offspring occur'", 8062, "JGn"),
              W("unen tegaałch'eleege", "June-July", 7973, "MBn")],
         andrews=(None, "When animals have young", "p. 73"), season="summer", motif="summer_sled",
         notes=[("Of unen tegaałch'eleege Bessie Barnabus said: \"when baby animals run around\".",
                 "BB in MBn, MT lexicon l. 7976")]),
    dict(key="s11", mt="unenh ch'eleghi", short="fish are running", lit="fish running month", greg="July",
         line=14131, who="MBn, JGn",
         alt=[W("łuuge zaa'", "July, lit. '(king) salmon month'", 14596, "EA")],
         andrews=None, season="summer", motif="figure_e",
         notes=[("Smith 2022 glosses it 'Fish [King Salmon] Run Month'.", "Smith 2022 p. 80")]),
    dict(key="s12", mt="ch'et'ąą' tsiik zaa'", short="leaves turn yellow", lit="yellow leaves month",
         greg="August", line=21101, who="JGn",
         alt=[W("ch'et'ąą' tsiik zaa'", "August", 18487, "MBn, JGn")],
         andrews=("Ch'it'aa tsik dza", "Leaves turn yellow", "p. 74"), season="summer", motif="five_figures",
         notes=[("Bessie Barnabus: \"leaves are getting yellow\".", "BB in MBn, MT lexicon l. 18490"),
                ("tsiik is the ochre color.", "MT lexicon l. 21099")]),
]

LEAP = dict(key="leap", mt="ninchuun naaghe'", short="bull moose's eye", lit="bull moose's eye",
            greg="fall: moose season, big moon time, fall moon", line=3769, who="EA, CMC",
            alt=[], andrews=None, season="fall", motif="forked",
            notes=[("The lexicon marks it as the intercalary moon: \"EA, CMC intercalary Moon\".",
                    "MT lexicon l. 3772"),
                   ("Sky Unenh adds it after ninchuundeeghi in any year in which thirteen moons fall between "
                    "one solstice moon and the next.", "Sky Unenh rule"),
                   ("Compare Lower Tanana nuchuni nagha' 'bull moose month' (September), where nagha' 'eye' also "
                    "means 'month'.", "LTDD p. 303, as given in Sky Dodetili")])

BY_KEY = {m["key"]: m for m in MOONS + [LEAP]}
COMMON_ORDER = [m["key"] for m in MOONS]
LEAP_AFTER = 1          # the leap moon follows the first moon
LEAP_ORDER = COMMON_ORDER[:LEAP_AFTER] + ["leap"] + COMMON_ORDER[LEAP_AFTER:]
SOLSTICE_KEY = "s04"    # saa tsidl
SPRING_KEY = "s07"      # ch'etthaa zaa', the March moon (plays Nisan under the Hebrew rules)
WARM = {"s10", "s11", "s12", "s01"}     # the four warm moons of the rock-art pairing (decoration)

# ------------------------------------------------------------------------------------------------ days
# Days of the week, Monday first. The lexicon has only Saturday. The others follow the Lower Tanana names
# (LTDD p. 164: Tuesday to Friday are 'second day' to 'fifth day'), with the Middle Tanana word for day,
# dzeen, and the Middle Tanana numeral stems.
WEEKDAYS = [
    dict(n=1, eng="Monday", **W("dzeenyiit tl'ąą", "after Sunday", None, "", "derived",
         "Lower Tanana dranh tl'oghenh 'the following day' has no Middle Tanana match in the lexicon. Built from "
         "the derived Sunday name and tl'ąą 'after' (MT lexicon l. 15600). The least certain of the day names.")),
    dict(n=2, eng="Tuesday", **W("naatiix dzeen", "second day", None, "", "derived",
         "Lower Tanana notix drana 'second day'. naatiix 'twice' (MT lexicon l. 17986, EM37) matches LT notix; "
         "dzeen is 'day' (l. 7404).")),
    dict(n=3, eng="Wednesday", **W("taax dzeen", "third day", None, "", "derived",
         "Lower Tanana tox drana. taax- 'three times' is in taaxu deetaan 'thirty' (MT lexicon l. 17080) and "
         "taaxde 'three times' (l. 25220).")),
    dict(n=4, eng="Thursday", **W("deneyh dzeen", "fourth day", None, "", "derived",
         "Lower Tanana deneyh drana. deneyh- 'four times' is in deneyhxu deetaan 'forty' (MT lexicon l. 5513).")),
    dict(n=5, eng="Friday", **W("ałts'en dzeen", "fifth day", None, "", "derived",
         "Lower Tanana oɬts'ena drana 'the fifth day'. ałts'en- 'five' is in ałts'en uk'et 'fifteen' "
         "(MT lexicon l. 1265) and ałts'enxu deetaan 'fifty' (l. 1267).")),
    dict(n=6, eng="Saturday", **W("dzeenh ts'ę' dzeen", "Saturday", 7411)),
    dict(n=7, eng="Sunday", **W("dzeenyiit", "Sunday, holiday", None, "", "derived",
         "Lower Tanana dranhyit 'Sunday, holiday': LT dranh 'day' matches MT dzeen; LT -yit 'inside' matches "
         "MT -yiit 'inside P' (MT lexicon l. 25130).")),
]

# ----------------------------------------------------------------------------------------------- moon
MOON_WORDS = dict(
    moon=W("tetth zaa'", "moon", 17956, "JGa", lit="night sun"),
    sun_month=W("saa, zaa'", "sun; month", 25745),
    month_of=W("-nenh", "the month of", 15570),
    new=W("tetth zaa' naaghiłgheetl", "the moon got dark: new moon, no moon seen", None, "", "composed",
          "tetth zaa' 'moon' + naaghiłgheetl 'it got dark' (MT lexicon l. 9471, NMn)."),
    waxing=W("tetth zaa' noch'eteedlchaax", "the moon starts to get larger: waxing crescent", None, "", "composed",
             "From the January name unen saa noch'eteedlchaax 'month sun starts to get larger' (MT lexicon "
             "l. 25772), with tetth zaa' 'moon' in place of saa 'sun'."),
    half=W("ughaann'ts'ę'", "half (of the moon): first quarter", 9084, "em49"),
    waxing_gibbous=W("tetth zaa' teełchox", "the moon is kind of big: waxing gibbous", None, "", "composed",
                     "teełchox 'it is kinda big' (MT lexicon l. 3284)."),
    full=W("tetth zaa' dlebaaddhe", "the moon is round: full moon", None, "", "composed",
           "dlebaaddhe 'it is round' (MT lexicon l. 2493)."),
    waning_gibbous=W("tetth zaa' naateetlgheetl", "the moon is starting to get dark: waning gibbous", None, "",
                     "composed", "naateetlgheetl 'it is starting to get dark' (MT lexicon l. 9475, NMn)."),
    last_half=W("ughąą'ts'e diitaatl'ets", "half of it became dark: last quarter", 758, "",
                lit="half the moon became dark"),
    waning_crescent=W("tetth zaa' naaghełgheł", "the moon is getting dark: waning crescent", None, "", "composed",
                      "naaghełgheł 'it is getting dark' (MT lexicon l. 9473, NMn)."),
    shining=W("nach'ildzeeyh", "something (the moon) is shining", 7472),
    rose=W("xeech'eghii'ąą", "the moon started to rise", 760),
    halo=W("unaach'edeeniit'eyh", "halo around the moon", 19216, "EM49"),
    man=W("deneh uyii deedhdaane", "the man in the moon", 15244, "em49"),
)

SUN_WORDS = dict(
    sun=W("dzęę zaa", "sun", 25747, "SG", lit="day sun"),
    solstice=W("yeets diitl'igi dzeen", "solstice, Christmas", 20103, "em1"),
    noon=W("tth'iitoxtl'ide ninii'ąą", "it is midday", 747),
    today=W("dzeen", "today", 7404, "SG"),
    day=W("dzęę", "day", 7402),
    new_year=W("una'ultuni", "the new year, the next period of time", 18224, "EM20", lit="being attached to it"),
    springtime=W("saanaat", "springtime", 25754, lit="across from sun"),
    christmas=W("dzęę teedle'aay", "Christmas", 962, lit="important day"),
)

# --------------------------------------------------------------------------------------------- seasons
SEASONS = {
    "fall": W("xeyh ts'ę'", "fall, autumn", 9994, "EM9"),
    "winter": W("xeyh", "winter", 9989, "JGa"),
    "midwinter": W("xeyh ch'eghąą'", "mid-winter", 9080),
    "spring": W("xałgųųłde", "spring season", 8596),
    "late_spring": W("dęy'", "springtime", 5575, "EM9"),
    "summer": W("shęę", "summer", 16869, "SG"),
}

# ------------------------------------------------------------------------------------------ the alphabet
# Letters as the lexicon writes them, each with a short word from the lexicon (line given). The sound notes are
# short summaries in the app's own words, after the Lower Tanana notes in Sky Dodetili; they are not from the
# lexicon and should be checked.
ALPHABET = [
    ("a", "ba'", "dry fish", 2528, "short a, as in 'dad'"),
    ("aa", "saa", "sun", 25782, "long a: a doubled vowel is long"),
    ("ą", "ląą", "many", 13325, "nasal a (the hook marks a nasal vowel)"),
    ("e", "beł", "sleep", 2810, "a short, weak vowel, as in 'sofa'"),
    ("ee", "xee", "grease", 9229, "long e"),
    ("ę", "dęy'", "springtime", 5579, "nasal e"),
    ("i", "ni", "mind, thoughts", 16417, "short i"),
    ("ii", "siis", "sheefish", 26181, "long i, as in 'machine'"),
    ("į", "nį'", "earth, land, ground", 16683, "nasal i"),
    ("o", "xos", "thorn", 10194, "as in 'caught'"),
    ("ǫ", "dǫ'", "blow fly", 5897, "nasal o"),
    ("u", "unyiyh", "blackfish", 23916, "short u"),
    ("uu", "nuun", "grizzly bear, brown bear", 16776, "long u, as in 'boot'"),
    ("ų", "k'ųų'", "roe, fish eggs", 13052, "nasal u"),
    ("'", "'aak", "fog", 1012, "glottal stop, the catch in 'uh-oh'"),
    ("b", "beet", "lake trout", 2247, "unaspirated, like b in 'book'"),
    ("ch", "chąą", "rain, rainfall", 3228, "as in 'church'"),
    ("ch'", "ch'ąą", "food", 4093, "ch with a glottal catch"),
    ("d", "dǫ'", "blow fly", 5897, "unaspirated, like the t in 'star'"),
    ("ddh", "ddheł", "mountain", 6127, "the d + th of 'add the'"),
    ("dh", "dhegini", "dry fish", 8384, "as th in 'the'"),
    ("dl", "dlaat", "moss, algae", 7021, "the d + l of 'we'd like'"),
    ("dz", "dzenh", "muskrat", 7612, "as dz in 'adze'"),
    ("g", "gah", "rabbit, snowshoe hare", 8075, "unaspirated g"),
    ("gh", "gheli", "good, nice", 9662, "a voiced, gargled sound at the back of the mouth"),
    ("h", "honh", "river", 10419, "as in 'half'"),
    ("j", "jeth", "hook, fish hook", 10649, "as in 'judge'"),
    ("k", "kǫ'", "fire", 11855, "aspirated k"),
    ("k'", "k'is", "red alder", 12688, "k with a glottal catch"),
    ("l", "le'", "maybe, perhaps", 14088, "as in 'leaf'"),
    ("ł", "łox", "large jigging hook", 14637, "a breathy, voiceless l (the LTDD's ɬ)"),
    ("m", "'aamiin", "amen", 1045, "as in 'moon' (rare)"),
    ("n", "nax", "eye", 15107, "as in English"),
    ("s", "sex", "hook used in the winter solstice guessing game", 26097, "as in 'sea'"),
    ("sh", "shí'", "meat", 16903, "as in 'sharp'"),
    ("t", "tos", "blunt arrow", 18235, "aspirated t"),
    ("t'", "t'uus", "bark of cottonwood, spruce", 19414, "t with a glottal catch"),
    ("th", "thaa", "voice, speech", 6250, "as th in 'think'"),
    ("tl", "tlox", "oil, liquefied fat", 19598, "t that ends as ł"),
    ("tl'", "tl'aas", "lake snail", 19680, "tl with a glottal catch"),
    ("ts", "tsa'", "beaver", 20607, "as ts in 'cats'"),
    ("ts'", "ts'ax", "hat", 21603, "ts with a glottal catch"),
    ("tth", "tthee", "stone, rock", 22752, "t + th"),
    ("tth'", "tth'ik", "osprey", 23716, "tth with a glottal catch"),
    ("x", "xetl", "sled", 9931, "a rasping sound at the back of the mouth"),
    ("xw", "xwnex", "house", 15450, "x with rounded lips"),
    ("y", "yaa", "sky", 23975, "as in 'you'"),
    ("z", "zen", "black", 26036, "as in 'zoo'"),
]

CITATIONS = {
    "MBn": "Mertie Baggen's notes", "JGn": "Janice Gould's 1982 notes", "JGa": "Janice Gould's 1982 recordings",
    "NMn": "Nancy McRoy's 1967 Salcha notes", "RMa": "Robert McKennan's 1962 recordings", "EA": "Andrews 1975",
    "BB": "Bessie Barnabus", "EM": "Eva Moffit", "AL": "Abraham Luke",
}


# Sky words that Cannon (2021) compares across the Northern Dene languages, citing this lexicon (as Kari 2019b).
# ``cannon`` is the printed page of Cannon's comparative table or discussion.
SKY_WORDS = dict(
    star=dict(W("sę'", "star (Salcha; Goodpaster sen')", 26085, "RMa, JGa, AL1"), cannon="p. 238"),
    traveler=dict(W("Saatedlech'eeghe", "the Traveler of the story cycle", 4132, "EM37",
                    lit="goes in anger at the sun"), cannon="p. 203"),
    northern_lights=dict(W("yaadiibeey, yaanebeey", "northern lights", 2313, "NMn"), cannon="p. 391"),
    meteors=dict(W("niłudee'iin needletos", "meteors collided", 18242, lit="cousins collided"), cannon="p. 401"),
    rainbow=dict(W("saabiil'", "rainbow", 25762, lit="sun snare"), cannon="p. 432"),
    lunar_halo=dict(W("unaxwch'eneeniit'iyh", "there is a ring around it (the moon)", 19211, "em1"),
                    cannon="p. 429"),
)


# Fishing, food and house words in Mishler 1986, with the lexicon's own spelling and line. "mishler" is Mishler's
# spelling and page. G = Goodpaster dialect.
FISH_WORDS = dict(
    fish_trap=dict(W("ushyii ch'elegh", "fish trap (Goodpaster), lit. '(fish) swim in it'", 14138, "JGa, Mishler 86"),
                   mishler="uushii ch'elegh, p. 15"),
    weir=dict(W("hwtsith", "fish weir, fish fence", 21290), mishler="hwtseth, p. 17"),
    fermented=dict(W("dzennax", "whole fermented fish; storage pit for fermented fish (Goodpaster)", 7647, "AL6"),
                   mishler="dzanax, p. 16"),
    king=dict(W("łuuge che'e", "king salmon", 14587), mishler="king salmon, p. 15"),
    chum=dict(W("thiyi", "'dog' salmon, late chum salmon", 6896), mishler="chum or dog salmon, p. 18"),
    moss_house=dict(W("dlaat shyex", "moss house, winter house (Goodpaster)", 7030, "Mishler 86"),
                    mishler="dlaat zhax, p. 29"),
    skin_house=dict(W("-dheth", "skin, skin house (Goodpaster)", 6819, "RMa"), mishler="ch'edheth zhax, p. 29"),
    delta_people=dict(W("Xuteth Cheeg Xut'een", "Delta River mouth people (can include the Goodpaster band)", 17914,
                        lit="pass mouth people"), mishler="Teth Chaege 'Big Delta village', p. 15"),
)


# Plants and materials named in the subsistence notes, as the lexicon writes them.
PLANT_WORDS = [
    W("tth'iigha' jige'", "blueberry, lit. 'real berries'", 10769),
    W("ntl'et", "lowbush cranberry", 19894, "MBn"),
    W("neełteedzi", "bog cranberry, lit. 'one that reclines'", 17740, "NMn"),
    W("jiiz naaghe'", "crowberry, red bearberry, lit. 'camprobber's eye'", 10756, "AL5"),
    W("naandenuuy", "red currants", 16794),
    W("xos t'ąą'", "rose", 10196),
    W("tsaath", "wild potato (Hedysarum alpinum)", 20552, "MBn"),
    W("guuth", "wild rhubarb", 8728),
    W("ch'elaak'iy'", "large Hudson Bay tea (Labrador tea)", 12911, "MBn"),
    W("tth'enhmene'", "wormwood, artemisia", 2910),
    W("k'iiyh", "birch, birch bark", 12596),
    W("k'iił", "birch sap", 12614),
    W("dzeex", "spruce pitch", 7376),
    W("łts'iyh", "birch fungus, fungus ashes", 22478, "RMa"),
    W("k'iy'", "willow", 12891),
    W("ch'elaataane'", "inner willow bark, cambium", 17311, "JGa, Al5"),
    W("xeyh", "spruce roots", 10002, "RMa"),
    W("dlaat", "moss", 7021, "NMn"),
    W("t'egheth", "cottonwood", 9909),
    W("duuł", "dry wood, firewood, fuel", 5989, "JGa, NMn, RMa"),
    W("tsiyh", "ochre", 21090, "MBn"),
    W("ch'eniye'", "mushroom", 16362, "JGa"),
]


def all_words() -> list[dict]:
    """Every word dict in this module (moons and their other names, days, moon, sun and season words)."""
    out = []
    for m in MOONS + [LEAP]:
        out.append(W(m["mt"], m["greg"], m["line"], m["who"]))
        out += m["alt"]
    out += WEEKDAYS + list(MOON_WORDS.values()) + list(SUN_WORDS.values()) + list(SEASONS.values())
    out += [{k: v for k, v in w.items() if k != "cannon"} for w in SKY_WORDS.values()]
    out += [{k: v for k, v in w.items() if k != "mishler"} for w in FISH_WORDS.values()]
    out += PLANT_WORDS
    return out


def all_strings() -> list[str]:
    """Every Middle Tanana string in this module (used by the spelling checks in the tests)."""
    return [w["mt"] for w in all_words()] + [a[0] for a in ALPHABET] + [a[1] for a in ALPHABET]


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def moon(key: str) -> dict:
    return BY_KEY[key]


def order(leap: bool) -> list:
    return list(LEAP_ORDER if leap else COMMON_ORDER)


def gloss(m: dict) -> str:
    """The lexicon's literal translation in quotes, or the app's short label."""
    return f"'{m['lit']}'" if m.get("lit") else m["short"]


# The attested pieces of every composed or derived form, with the lexicon line of each (checked by
# tools/check_mtlex.py, so that each part of a proposal rests on a written form).
PARTS = {
    "dzeenyiit tl'ąą": [("dzeen", 7404), ("-yiit", 25129), ("tl'ąą", 15600)],
    "naatiix dzeen": [("naatiix", 17986), ("dzeen", 7404)],
    "taax dzeen": [("taaxu deetaan", 17080), ("taaxde", 25220), ("dzeen", 7404)],
    "deneyh dzeen": [("deneyhxu deetaan", 5513), ("dzeen", 7404)],
    "ałts'en dzeen": [("ałts'en uk'et", 1265), ("ałts'enxu deetaan", 1267), ("dzeen", 7404)],
    "dzeenyiit": [("dzeen", 7404), ("-yiit", 25129)],
    "tetth zaa' naaghiłgheetl": [("tetth zaa'", 17956), ("naaghiłgheetl", 9471)],
    "tetth zaa' noch'eteedlchaax": [("tetth zaa'", 17956), ("unen saa noch'eteedlchaax", 25772)],
    "tetth zaa' teełchox": [("tetth zaa'", 17956), ("teełchox", 3284)],
    "tetth zaa' dlebaaddhe": [("tetth zaa'", 17956), ("dlebaaddhe", 2493)],
    "tetth zaa' naateetlgheetl": [("tetth zaa'", 17956), ("naateetlgheetl", 9475)],
    "tetth zaa' naaghełgheł": [("tetth zaa'", 17956), ("naaghełgheł", 9473)],
}


# Sky Moons starts the week on Sunday: Day 1 is Sunday and Day 7 is Saturday. The list above is written Monday
# first, as the sources count; each name stays with its own weekday, and only the order and numbers change.
WEEKDAYS = [WEEKDAYS[6]] + WEEKDAYS[:6]
for _n, _w in enumerate(WEEKDAYS, 1):
    _w["n"] = _n
