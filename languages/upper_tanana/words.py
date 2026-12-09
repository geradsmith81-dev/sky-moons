# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Upper Tanana (Tetlin) Dene words used by Sky Ch'aldzeek, with their sources and their standing.

Source of the Upper Tanana forms:
  * Paul Milanowski, Nee'aaneegn' Tetlin Dictionary (as derived and updated from the Tetlin Junior Dictionary of
    1979), 2007. Cited as "TD" with its section and printed page:
      - "TD NV p. 12"   the Non-Verb Section, pages 1-21;
      - "TD V p. 6"     the Verb Section, General Category, pages 1-22;
      - "TD VS p. 7"    the Verb Section, Special Category, pages 1-7 (handling verbs, 'come' and 'go' verbs,
                        impersonal verbs);
      - "TD V intro"    the Verb Section introduction (pages i-viii), on subject markers and verb forms.
    The copy used is a scan of the printed dictionary (supplied by Gerad Smith). Every form below was read from the
    page images, not from the scan's OCR text, with the dictionary's hooks (ą, ę, į, ǫ), barred l (ł), ü and
    accents (á, é, ó) as printed.

The moon names are the Upper Tanana calendar that Robert McKennan recorded from three old men in 1929-30
(McKennan, The Upper Tanana Indians, 1959, pp. 111-112, cited "McKennan 1959 p. N"), in McKennan's own spelling.
The seasonal notes also come from McKennan 1959 and from his field journals (Mishler and Simeone, eds., Tanana and
Chandalar: The Alaska Field Journals of Robert A. McKennan, 2006, cited "Mishler and Simeone 2006 p. N").

The dictionary has no names for the days of the week and no words for the phases of the moon. Following Gerad
Smith's instruction, the app builds those from attested Tetlin words by the grammar and word-formation patterns of
the Lower Tanana Dene Dictionary (Kari 2024; "LTDD"), with the Middle Tanana lexicon (Kari, v. 2.3) and the
Tanacross Learners' Dictionary (Arnold and Holton 2009) as neighboring witnesses of the same patterns.

Every form carries a status:
  * "attested"  the form is written in the dictionary at the page given, with the gloss given there;
  * "composed"  a phrase made only of attested Upper Tanana words, put together by this app. The words are attested;
                the phrase is not. It needs checking with speakers;
  * "derived"   a form or a use the dictionary does not have, built by this app by applying a Lower Tanana pattern to
                attested Upper Tanana words. ``how`` says how. It is a proposal only, and must be checked with
                speakers before it is used elsewhere.

Spelling is the dictionary's, in Unicode NFC, with the straight apostrophe ' for the glottal stop. Where the
dictionary gives two spellings (for example dibee and dibeh 'Dall sheep'), the app keeps the one on the page it
cites and names the other.
"""
from __future__ import annotations

import unicodedata

SOURCE = "Milanowski, Nee'aaneegn' Tetlin Dictionary (2007)"
SOURCE_SHORT = "TD"

STATUS_LABEL = {"attested": "attested",
                "composed": "phrase composed by the app from attested Upper Tanana words: check with speakers",
                "derived": "derived by the app from Lower Tanana patterns: check with speakers"}


def u(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def W(ut: str, gloss: str, src: str = "", status: str = "attested", how: str = "", lit: str | None = None,
      reading: str = "") -> dict:
    """One word or phrase with its source. ``reading``: a note on letters that could not be read clearly."""
    return dict(ut=u(ut), gloss=gloss, src=src, status=status, how=how, lit=lit, reading=reading)


def nv(p: int) -> str:
    """'TD NV p. 12': the Non-Verb Section of the Tetlin Dictionary, printed page p."""
    return f"{SOURCE_SHORT} NV p. {p}"


def vb(p: int) -> str:
    """'TD V p. 6': the Verb Section, General Category, printed page p."""
    return f"{SOURCE_SHORT} V p. {p}"


def vs(p: int) -> str:
    """'TD VS p. 7': the Verb Section, Special Category, printed page p."""
    return f"{SOURCE_SHORT} VS p. {p}"


TD = SOURCE


def ref(w: dict) -> str:
    """'TD NV p. 12', or 'not in the dictionary'."""
    return w.get("src") or "not in the dictionary"




# ----------------------------------------------------------------------------------------------- moons
# The moon names are McKennan's Upper Tanana calendar, recorded from three old men in 1929-30 and printed in
# The Upper Tanana Indians (McKennan 1959 pp. 111-112) in his own spelling: c is the 'ch' sound (tcitciun), and
# the suffix -sa is, McKennan says, "the native term for moon" (Tetlin saa 'sun', TD NV p. 13). Where he gives two
# names for one month, the first is the main form and the second is in ``alt``. Where a name's first word is an
# attested Tetlin word, ``reading`` proposes the name in the Tetlin Dictionary's spelling; that reading is derived
# (the app's, not McKennan's or the dictionary's) and is flagged where it is shown.
# Fields: key, ut (McKennan's form), short (English label on the wheel), lit (McKennan's translation), greg
# (Gregorian month), month (the month the subsistence notes are filed under), src, how, parts (attested pieces of
# the Tetlin-spelling reading), alt ((form, translation) pairs), reading, season, motif, notes ((text, source)).
MCK = "McKennan 1959 p. 111"
MCK2 = "McKennan 1959 p. 112"
SAA = ("saa", nv(13))


def _moon(key, mck, short, lit, greg, month, src, how, parts, season, motif, notes, alt=(), td=""):
    """td is the app's Tetlin-spelling name (derived, shown first); mck is McKennan's recorded form."""
    return dict(key=key, ut=u(td), short=short, lit=lit, greg=greg, month=month, src="", status="derived",
                how=how, parts=[(u(a), b) for a, b in parts], mckennan="", mck=u(mck), mck_src=src, season=season,
                motif=motif, notes=notes, alt=[(u(a), b) for a, b in alt], reading="", td=u(td))


def _read(form, parts):
    return (f"The app writes it {form} in the Tetlin Dictionary's spelling (derived: check): "
            + "; ".join(f"{a} ({b})" for a, b in parts) + ".")


DE = ("de'", nv(14))
DE_HOW = ("Where McKennan's name is a description, the app follows the Lower Tanana pattern of a clause with de "
          "'when' (niɬdrana srodedax de 'when the sun divides the days', LTDD p. 507), written with the Tetlin "
          "particle de' 'future time, conditional (if)' (TD NV p. 14).")


_R01 = [("niichuun", nv(12)), SAA]
_R02 = [("dibee", nv(17)), SAA]
_R04 = [("saa", nv(13)), ("choh", nv(3))]
_R07 = [("ch'itthaayh", nv(9)), SAA]
_R09 = [("ch'igaay", nv(1)), SAA]

MOONS = [
    _moon("s01", "nitcun-sa", "bull moose rut", "moon when the bull moose ruts", "October", 10, MCK,
          "Recorded by McKennan, 1929-30. nitcun is probably the Tetlin niichuun 'bull (moose)'. " + _read("niichuun saa", _R01),
          _R01, "fall", "winter_sled",
          [("The first moon. \"The natives recognize thirteen lunar months, their year beginning in October with "
            "the rutting season of the moose.\"", MCK),
           ("The dictionary's words for fall ice: ch'insee 'ice that is flowing in water at fall freeze-up' and "
            "staaniideek 'ice that has frozen and stopped flowing (fall)'.", nv(10))],
          td="niichuun saa"),
    _moon("s02", "tabe-sa", "sheep rut", "moon when the sheep ruts", "November", 11, MCK,
          "Recorded by McKennan, 1929-30. tabe is probably the Tetlin dibee 'sheep' (dibeh, NV p. 2). "
          + _read("dibee saa", _R02),
          _R02, "winter", "yaachox",
          [("After \"the rut begins in November the rams become thin\", so sheep are hunted in the summer and "
            "fall instead.", "McKennan 1959 p. 34")],
          td="dibee saa"),
    _moon("s03", "tcitciun-sa", "hook game", "hook-game moon", "December, solstice time", 12, MCK,
          "Recorded by McKennan, 1929-30. tcitciun is the hook game; the Tetlin Dictionary's ch'ǫǫ is the "
          "old-time Christmas hook, held up in a doorway on the end of a stick to receive a gift (TD NV p. 10). "
          "McKennan's tcitciun is probably the same word. " + _read("ch'ǫǫ saa", [("ch'ǫǫ", nv(10)), SAA]),
          [("ch'ǫǫ", nv(10)), SAA], "winter", "circle",
          [("The moon of the winter solstice. In this app the solstice always falls in this moon.",
            "Sky Ch'aldzeek rule"),
           ("\"Formerly, an integral part of the native social life was the winter moon, roughly corresponding to "
            "our month of December, which was devoted almost entirely to the playing of games and the telling of "
            "stories.\" It came at the end of the winter caribou season, when meat was plentiful.",
            "McKennan 1959 p. 103"),
           ("First the old men told the stories; then two days of the hook game, tcitciun, \"actually a "
            "gift-exchange mechanism\"; then the hand game, men against women; then two or three days of "
            "bull-roarers from lodge to lodge.", "McKennan 1959 pp. 103-104"),
           ("The Tsa-o-sha, or transformer, \"cycle of stories was only narrated during the moon of tcitciun-sa\".",
            "McKennan 1959 p. 105"),
           ("By 1930 Christmas at the trading posts had taken its place: \"both the time and the practice of "
            "giving presents coincide with former customs.\"", "McKennan 1959 p. 104")],
          td="ch'ǫǫ saa"),
    _moon("s04", "satco", "big moon", "big moon. The sun begins to appear again after a long sleep",
          "January", 1, MCK,
          "Recorded by McKennan, 1929-30. Probably sa 'moon, sun' + tco 'big'. " + _read("saa choh", _R04)
          + " One of McKennan's three men called January dun-sa 'fourth moon' instead (in Tetlin spelling "
          "perhaps dan saa, dan 'four', TD NV p. 8).",
          _R04, "winter", "three_figures",
          [("\"One informant could not remember the descriptive term for January and hence resorted to a "
            "numerical one.\"", MCK)],
          alt=[("dun-sa", "fourth moon (McKennan 1959 p. 111)")], td="saa choh"),
    _moon("s05", "niltce-atc-dec", "longer days", "moon when the days grow longer", "February", 2, MCK2,
          "Recorded by McKennan, 1929-30. The only name without -sa: it ends in -dec, probably the Tetlin "
          "particle de' 'when'. " + DE_HOW + " "
          + _read("dziin nniah de' 'when the day is long'", [("dziin", nv(18)), ("nniah", vb(10)), DE]),
          [("dziin", nv(18)), ("nniah", vb(10)), DE], "winter", "figure_a",
          [("McKennan: moose hunting matters most \"in the late winter and early spring when the winter store of "
            "caribou has been consumed and before it is possible to hunt muskrat and ducks\".",
            "McKennan 1959 p. 34")],
          td="dziin nniah de'"),
    _moon("s06", "jishan-sa", "eagle", "eagle moon", "March", 3, MCK2,
          "McKennan recorded two names for March in 1929-30: tcit-thia-sa 'moon of the cold winds' and jishan-sa "
          "'eagle moon'. jishan is probably the Tetlin ch'ishyaann' 'golden eagle'; the first word of tcit-thia-sa "
          "has no clear match in the dictionary, so the app writes the eagle name. "
          + _read("ch'ishyaann' saa", [("ch'ishyaann'", nv(7)), SAA]),
          [("ch'ishyaann'", nv(7)), SAA], "spring", "figure_b",
          [("McKennan lists tcit-thia-sa 'moon of the cold winds' first for March; the app writes his other name, "
            "jishan-sa.", MCK2)],
          alt=[("tcit-thia-sa", "moon of the cold winds (McKennan 1959 p. 112)")], td="ch'ishyaann' saa"),
    _moon("s07", "tcit-thai-sa", "hawk", "hawk moon", "April", 4, MCK2,
          "Recorded by McKennan, 1929-30. tcit-thai is probably the Tetlin ch'itthaayh 'hawk (sparrow hawk, kestrel)'. "
          + _read("ch'itthaayh saa", _R07),
          _R07, "spring", "figure_c",
          [("The first geese of spring flew down the Nabesna on 23 April 1930.", "Mishler and Simeone 2006 p. 122")],
          td="ch'itthaayh saa"),
    _moon("s08", "ulthlua-sa", "soft snow", "moon when the snow is soft during the day but freezes at night",
          "May", 5, MCK2,
          "Recorded by McKennan, 1929-30. His first word has no clear match in the dictionary; the app names the "
          "moon with the dictionary's word for soft snow. " + _read("chiidn saa 'soft snow moon'",
                                                                  [("chiidn", nv(17)), SAA]),
          [("chiidn", nv(17)), SAA], "late_spring", "figure_d",
          [("\"In late May and early June, duck eggs afford a certain variety of diet.\"", "McKennan 1959 p. 35")],
          td="chiidn saa"),
    _moon("s09", "tcikai-sa", "young animals", "moon when the young animals are born", "June", 6, MCK2,
          "Recorded by McKennan, 1929-30. tcikai is probably the Tetlin ch'igaay 'baby animal'. "
          + _read("ch'igaay saa", _R09),
          _R09, "summer", "summer_sled",
          [("The dictionary's impersonal verb for 'born' is ihǫǫłįį.", vs(7))],
          td="ch'igaay saa"),
    _moon("s10", "hatca-de-sa", "new hair", "moon when the new hair appears on animals. The moose comes down off "
          "the hill", "July", 7, MCK2,
          "Recorded by McKennan, 1929-30. His name is a clause + de + sa; the app writes the clause with Tetlin "
          "words. " + DE_HOW + " " + _read("dhüh nanelshąą de' saa 'moon when the fur grows again'",
                                           [("dhüh", nv(8)), ("nanelshąą", vb(7)), DE, SAA]),
          [("dhüh", nv(8)), ("nanelshąą", vb(7)), DE, SAA], "summer", "figure_e",
          [("\"Practically all fishing on the upper Tanana is done in July.\"", "McKennan 1959 p. 62")],
          td="dhüh nanelshąą de' saa"),
    _moon("s11", "natcel-ka-sa", "moose fat", "moon when the moose fat is ready", "August", 8, MCK2,
          "Recorded by McKennan, 1929-30. Another of his men called August hatcinde-tciun-sa 'moon when the bull "
          "moose grows a little'. The app writes the first with Tetlin words. " + DE_HOW + " "
          + _read("diniign elk'aa de' saa 'moon when the moose is fat'",
                  [("diniign", nv(12)), ("elk'aa", vb(6)), DE, SAA]) + " McKennan's July name hatca-de-sa has the same shape, a clause + de + sa.",
          [("diniign", nv(12)), ("elk'aa", vb(6)), DE, SAA], "summer", "five_figures",
          [("McKennan gives two names for August; the app writes the first.", MCK2)],
          alt=[("hatcinde-tciun-sa", "moon when the bull moose grows a little (McKennan 1959 p. 112)")],
          td="diniign elk'aa de' saa"),
    _moon("s12", "nadil-be-sa", "winter coats", "moon when the animals take on their winter coats", "September",
          9, MCK2,
          "Recorded by McKennan, 1929-30. Another of his men called September naha-neto-sa 'moon when the moose "
          "hair grows longer'. The app writes the first with Tetlin words. " + DE_HOW + " "
          + _read("dhüh łtaanihshąą de' saa 'moon when the fur grows out'",
                  [("dhüh", nv(8)), ("łtaanihshąą", vb(7)), DE, SAA]) + " McKennan's July name hatca-de-sa has the same shape, a clause + de + sa.",
          [("dhüh", nv(8)), ("łtaanihshąą", vb(7)), DE, SAA], "fall", "raven_box",
          [("McKennan gives two names for September; the app writes the first.", MCK2)],
          alt=[("naha-neto-sa", "moon when the moose hair grows longer (McKennan 1959 p. 112)")],
          td="dhüh łtaanihshąą de' saa"),
]

LEAP = _moon("leap", "tcitan-sea-sa", "red leaves", "moon when the leaves turn red",
             "early fall, when needed", 9, MCK2,
             "Recorded by McKennan, 1929-30, as the intercalary moon, with two names: dinde-ditcin-kla-sa 'moon "
             "when the moose horn peels and turns white' and tcitan-sea-sa 'moon when the leaves turn red'. The "
             "first has no clear match in the dictionary; tcitan is probably the Tetlin ch'it'ąą' 'leaves', so the "
             "app writes the second name. " + _read("ch'it'ąą' deltal saa",
                                                         [("ch'it'ąą'", nv(11)), ("deltal", nv(16)), SAA]),
             [("ch'it'ąą'", nv(11)), ("deltal", nv(16)), SAA], "fall", "forked",
             [("McKennan lists the intercalary moon after September. \"Since the year is nonastronomical the "
               "discrepancy between a solar year and thirteen lunar months is of no consequence; and since all the "
               "months are described in terms of natural phenomena the calendar is constantly adjusting itself.\"",
               MCK),
              ("Sky Ch'aldzeek adds it at the end of the year, after the winter-coats moon, in any year in which "
               "thirteen moons fall between one solstice moon and the next. That rule is the app's.",
               "Sky Ch'aldzeek rule")],
             alt=[("dinde-ditcin-kla-sa", "moon when the moose horn peels and turns white (McKennan 1959 p. 112)")],
             td="ch'it'ąą' deltal saa")

BY_KEY = {m["key"]: m for m in MOONS + [LEAP]}
COMMON_ORDER = [m["key"] for m in MOONS]
LEAP_AFTER = len(COMMON_ORDER)      # the leap moon ends the year
LEAP_ORDER = COMMON_ORDER[:LEAP_AFTER] + ["leap"] + COMMON_ORDER[LEAP_AFTER:]
SOLSTICE_KEY = "s03"    # tcitciun-sa, the hook-game moon (December)
SPRING_KEY = "s06"      # tcit-thia-sa, the March moon (plays Nisan under the Hebrew rules)
WARM = {"s09", "s10", "s11", "s12"}     # the four warm moons of the rock-art pairing (decoration)

# ------------------------------------------------------------------------------------------------ days
# Days of the week, Monday first. The dictionary has no day names. Lower Tanana calls Tuesday to Friday the
# 'second' to 'fifth day' (notix drana, tox drana, deneyh drana, oɬts'ena drana, LTDD p. 164) and Sunday dranhyit
# 'Sunday, holiday' (lit. 'inside day'); the app follows it with the dictionary's numerals and dziin 'day'.
_DAY = "dziin 'day, daytime, today' (TD NV pp. 6, 18)"
WEEKDAYS = [
    dict(n=1, eng="Monday", **W("ch'ittheh dziin", "first day", "", "derived",
         "ch'ittheh 'first' (TD NV p. 8) + " + _DAY + ", to match the numbered days that follow. Lower Tanana "
         "calls Monday dranh tl'oghenh 'the following day', which has no match in the dictionary. The least "
         "certain of the day names.")),
    dict(n=2, eng="Tuesday", **W("łaakey dziin", "second day", "", "derived",
         "Lower Tanana notix drana 'second day'. łaakey 'two' (TD NV p. 19) + " + _DAY + ".")),
    dict(n=3, eng="Wednesday", **W("taagn dziin", "third day", "", "derived",
         "Lower Tanana tox drana. taagn 'three' (TD NV p. 18) + " + _DAY + ".")),
    dict(n=4, eng="Thursday", **W("dan dziin", "fourth day", "", "derived",
         "Lower Tanana deneyh drana. dan 'four' (TD NV p. 8) + " + _DAY + ".")),
    dict(n=5, eng="Friday", **W("ahts'ąy dziin", "fifth day", "", "derived",
         "Lower Tanana oɬts'ena drana 'the fifth day'. ahts'ąy 'five' (TD NV p. 8) + " + _DAY + ".")),
    dict(n=6, eng="Saturday", **W("dziin ts'ą' dziin", "the day toward the day (Saturday)", "", "derived",
         "Middle Tanana dzeenh ts'ę' dzeen 'Saturday' (MT lexicon l. 7411), word for word with Tetlin dziin 'day' "
         "and ts'ą' 'to, toward' (TD NV p. 19).")),
    dict(n=7, eng="Sunday", **W("dziin shiit choh", "holiday, day of special significance (for Sunday)", nv(9),
         "derived",
         "Attested as dziin shiit choh 'holiday, day of special significance' (TD NV p. 9), lit. 'day inside big'. "
         "Lower Tanana dranhyit 'Sunday, holiday' is built the same way, 'day' + 'inside'; the use of the Tetlin "
         "holiday word for Sunday follows Lower Tanana and is the app's.", lit="day inside big")),
]

# ----------------------------------------------------------------------------------------------- moon
# The dictionary has the word for the moon but none for its phases. Each phase is a phrase of ch'aldzeek 'moon'
# and an attested impersonal verb, after the Lower Tanana descriptions (LTDD pp. 55, 351) and the Upper Tanana
# elders' 'the moon gets fat' (Cannon 2021 p. 340).
_NARROW = W("ch'aldzeek hǫǫts'eek", "the moon is narrow: a crescent", "", "composed",
            "ch'aldzeek 'moon' (TD NV pp. 12, 13) + hǫǫts'eek 'narrow' (TD VS p. 7), after Lower Tanana "
            "noch'edit'onh 'narrow moon' (LTDD p. 55).")
_FAT = W("ch'aldzeek elk'aa", "the moon is fat: the moon grows toward the full", "", "composed",
         "ch'aldzeek 'moon' (TD NV p. 13) + elk'aa 'fat' (verb, TD V p. 6), after the Upper Tanana elders Roy and "
         "Cora David, for whom a growing moon 'becomes fat' (Cannon 2021 p. 340).")
_SMALL = W("ch'aldzeek hǫǫtsuul", "the moon is small: the moon wanes", "", "composed",
           "ch'aldzeek 'moon' (TD NV p. 13) + hǫǫtsuul 'small' (TD VS p. 7).")
MOON_WORDS = dict(
    moon=W("ch'aldzeek", "moon", nv(13)),
    sun_month=W("saa", "sun (the dictionary has no word 'month'; McKennan's month names end in -sa 'moon')", nv(13)),
    month=W("-sa", "moon: the ending of McKennan's month names, \"the native term for moon\" (Tetlin saa 'sun')",
            "McKennan 1959 p. 111"),
    moonlight=W("neldzeegn", "light, the thing that shines (the dictionary has no word for moonlight)", nv(11)),
    new=W("ch'aldzeek kol", "no moon: the new moon, no moon seen", "", "composed",
          "ch'aldzeek 'moon' (TD NV p. 13) + kol 'no, nothing, it is missing, it is lacking' (TD NV p. 13)."),
    waxing=_NARROW,
    half=_FAT,
    waxing_gibbous=_FAT,
    full=W("ch'aldzeek tatnelts'ak", "the moon is full", "", "composed",
           "ch'aldzeek 'moon' (TD NV p. 13) + tatnelts'ak 'full' (TD VS p. 7), after Lower Tanana tetth zro' "
           "k'ananaleyonh 'the moon is full' (LTDD p. 351)."),
    waning_gibbous=_SMALL,
    last_half=_SMALL,
    waning_crescent=_NARROW,
    belly=W("-tsaal'", "belly: a Tanacross elder called a crescent moon lying on its back 'my belly', a sign of "
            "good luck (Larry Jonathan, in Cannon 2021 p. 340)", nv(3)),
)

SUN_WORDS = dict(
    sun=W("saa", "sun", nv(18)),
    today=W("dziin", "day, today, daytime", nv(18)),
    morning=W("k'ahman'", "morning", nv(18)),
    daybreak=W("utgaay", "light, early morning (daybreak)", nv(11)),
    evening=W("naatehxeeł", "evening", nv(18)),
    night=W("tadn", "night, night-time", nv(18)),
    tomorrow=W("k'aadąą de'", "tomorrow", nv(19)),
    yesterday=W("k'aadąą dą'", "yesterday", nv(19)),
    sky=W("yaa", "sky", nv(17)),
    star=W("san'", "star", nv(18)),
    sunny=W("hesaadįh'ąą", "it shines (as does the sun): Hesaadįh'ąą 'The sun is shining'", vb(16)),
    sunshine=W("saa hedįh'ąą", "the sun is shining", vb(16)),
    clock=W("saa k'ełach'ahtiił", "clock (also ła' aaxal)", nv(5)),
)

# --------------------------------------------------------------------------------------------- seasons
SEASONS = {
    "fall": W("nooluut", "fall", nv(19)),
    "winter": W("xay", "winter", nv(19)),
    "spring": W("saanįą'", "early spring", nv(19)),
    "late_spring": W("dąy", "late spring", nv(19)),
    "summer": W("shiin", "summer", nv(19)),
}
# Other time words in the dictionary's Time Category (TD NV pp. 18-19) and season-related words.
SEASONS_OTHER = dict(
    spring_alt=W("saania", "early spring (another spelling)", nv(17)),
    chinook=W("tsaał", "warm weather in winter (with warm wind / chinook)", nv(20)),
    cold_spell=W("unetk'üü", "cold spell", vb(3)),
    breakup=W("tanh teedeek", "spring break-up (ice moving out)", nv(13)),
    freezeup=W("ch'insee", "ice that is flowing in water at fall freeze-up", nv(10)),
    long_ago=W("k'ahdąą nąąnóó dą'", "a long time ago (long-time past)", nv(18)),
    long_ahead=W("k'ahdąą nąąnóó de'", "a long time ahead (long-time future)", nv(18)),
    mck_winter=W("hai", "winter, in McKennan's spelling (the dictionary's xay)", "McKennan 1959 p. 111"),
    mck_spring=W("daing", "spring, in McKennan's spelling (the dictionary's dąy)", "McKennan 1959 p. 111"),
    mck_summer=W("shin", "summer, in McKennan's spelling (the dictionary's shiin)", "McKennan 1959 p. 111"),
    mck_fall=W("natan-kag", "fall, in McKennan's spelling", "McKennan 1959 p. 111"),
)

# ------------------------------------------------------------------------------------------ weather and sky
SKY_WORDS = dict(
    star=W("san'", "star", nv(13)),
    aurora=W("yaadiibey", "northern lights", nv(13)),
    sky=W("yaa", "sky", nv(13)),
    clear_sky=W("yaa giat", "sky, clear", nv(17)),
    cloud=W("k'oh", "cloud", nv(13)),
    fog=W("ch'its'ał", "fog", nv(8)),
    rain=W("chąą", "rain (also chąą tu')", nv(13)),
    thunder=W("nahtan", "thunder", nv(13)),
    lightning=W("nahtan' künn'", "lightning", nv(11)),
    frost=W("soh", "frost", nv(13)),
    hail=W("ch'inłuut", "hail; immature berries (white, unripened)", nv(9)),
    sleet=W("taatsąą' ch'inłuut", "sleet", nv(13)),
    ice=W("tanh", "ice", nv(10)),
    icicle=W("łuut", "icicle, hail, glacier-type ice formations", nv(10)),
    snow=W("shyüh", "snow", nv(17)),
    soft_snow=W("chiidn", "snow, soft (also chidn)", nv(17)),
    coarse_snow=W("thaay", "snow, coarse", nv(17)),
    cold=W("ch'ikat", "cold", nv(6)),
    darkness=W("tł'üh", "darkness (also natł'at)", nv(6)),
)

# Harvest, travel and food words (Tetlin Dictionary), shown on the Subsistence page.
HARVEST_WORDS = dict(
    snare=W("gaał", "snare", nv(17)),
    fence=W("tthak", "fence (for caribou, fish, etc.)", nv(8)),
    fishnet=W("tehbiił", "fishnet", nv(8)),
    fish_trap=W("tee'aan", "fish trap", nv(8)),
    dipnet=W("üh", "dip net", nv(6)),
    fish_hook=W("łoh", "fish hook", nv(8)),
    pike_hook=W("sał", "pike hook, gaff hook", nv(15)),
    fish_knife=W("beetsal", "fish knife", nv(8)),
    trap=W("eeł", "trap", nv(19)),
    drying_rack=W("dahdzał", "drying rack", nv(7)),
    rack_poles=W("diits'eegn", "poles for drying rack (long)", nv(15)),
    cache=W("chinshiit", "cache (also dahtsaa)", nv(5)),
    temp_cache=W("tsaa", "cache, temporary", nv(5)),
    muskrat_cache=W("dzanh tsaa'", "muskrat candy (cache)", nv(13)),
    dry_fish=W("ba'", "fish, dried", nv(8)),
    dog_fish=W("tsilalkey", "dry fish for dog food", nv(8)),
    meat=W("shi'", "meat, food", nv(12)),
    fat=W("ch'ik'ah", "fat", nv(8)),
    bow=W("ts'įhtąy'", "bow (for shooting arrows)", nv(4)),
    rabbit_arrow=W("gah tüh", "arrow (for) rabbits", nv(2)),
    rifle=W("k'a'", "rifle, gun", nv(16)),
    sled=W("xał", "sled", nv(17)),
    toboggan=W("büh", "toboggan", nv(19)),
    snowshoes=W("aayh", "snowshoes (also aay)", nv(17)),
    birch_canoe=W("k'įį ts'ayh", "canoe, birch", nv(5)),
    skin_scraper=W("ch'iithoo", "skin scraper", nv(17)),
    moss_house=W("dlaat shyah", "house, moss (old time, before an axe was available)", nv(10)),
    log_house=W("ts'oo shyah", "house, log; temporary house when hunting", nv(10)),
)

# Animals and plants named in the subsistence notes.
ANIMAL_WORDS = dict(
    moose=W("diniign", "moose", nv(12)),
    bull_moose=W("niichuun", "bull (moose)", nv(12)),
    cow_moose=W("dishyüü", "cow (moose)", nv(12)),
    calf_moose=W("ditsiign", "calf (moose)", nv(12)),
    caribou=W("udzih", "caribou", nv(2)),
    sheep=W("dibee", "sheep (also dibeh, 'sheep, Dall')", nv(17)),
    bear=W("shoh", "bear, black bear", nv(2)),
    grizzly=W("ch'iliitthoo'", "grizzly bear", nv(2)),
    lynx=W("nįįduuy", "lynx (also kehkol)", nv(12)),
    marten=W("tsuugn", "marten", nv(12)),
    muskrat=W("dzanh", "muskrat", nv(2)),
    beaver=W("tsa'", "beaver", nv(3)),
    rabbit=W("gah", "rabbit, hare", nv(16)),
    wolf=W("tthiikaan", "wolf (also shyoo)", nv(20)),
    fish=W("łuugn", "fish, whitefish (also łuuk)", nv(8)),
    salmon=W("łuugn delt'al", "salmon", nv(8)),
    grayling=W("seejiil", "grayling", nv(8)),
    pike=W("ch'uljüüdn", "pike (northern)", nv(8)),
    sucker=W("taats'adn", "sucker", nv(8)),
    duck=W("dits'an", "duck", nv(4)),
    goose=W("xah", "goose, Canada goose", nv(4)),
    swan=W("taagoh", "swan", nv(18)),
    ptarmigan=W("k'atbah", "ptarmigan", nv(3)),
    spruce_grouse=W("dayh", "spruce grouse", nv(3)),
    raven=W("taatsąą'", "raven", nv(16)),
    porcupine=W("ts'iit", "porcupine", nv(15)),
    ling=W("ts'aan", "lincod (ling, burbot)", nv(11)),
    bird_eggs=W("ch'ixia'", "eggs (of birds)", nv(3)),
    fish_eggs=W("łuugn k'ǫǫ'", "fish eggs (also ch'ik'ǫǫ')", nv(8)),
)

# Plants: berries, roots, trees and other plants, from the dictionary's Berries Category (NV p. 3) and Plant
# Category (NV p. 15), read from the page images.
PLANT_WORDS = dict(
    plant=W("neshyee", "plant", nv(15)),
    blueberries=W("jign", "berries (blue)", nv(3)),
    bearberries=W("dihnayh", "bearberries", nv(3)),
    blackberries=W("naht'ea", "blackberries", nv(3)),
    cranberries=W("ntł'at", "cranberries", nv(3)),
    highbush=W("nanihnuul", "cranberries, highbush", nv(3)),
    nagoonberries=W("dant'ot", "nagoonberries", nv(3)),
    raspberries=W("danch'ogn", "raspberries", nv(3)),
    rose_hips=W("nchǫǫ", "rose hips (also nįhchǫǫ)", nv(3)),
    salmonberries=W("dankaal", "salmonberries", nv(3)),
    soapberries=W("łii jign", "soapberries", nv(3)),
    stinkfeet=W("tsąą'ttheel", "stink-feet berries", nv(3)),
    root=W("xayh", "root", nv(15)),
    root_food=W("tsüü", "root for eating", nv(15)),
    brush_roots=W("łǫǫ xay'", "roots, mountain brush", nv(16)),
    rhubarb=W("ts'iigǫǫ'", "rhubarb (wild)", nv(15)),
    mushroom=W("ch'inąy'", "mushroom", nv(15)),
    fireweed=W("gǫh", "fireweed (also gįǫ)", nv(15)),
    labrador_tea=W("ch'ilaak'ąy'", "Labrador tea plant (Neeshyah tah ch'ilaak'ąy' neshyee. 'Labrador tea grows by "
                   "our house.')", nv(11)),
    grass=W("tł'oh", "grass", nv(15)),
    moss=W("dlaat", "moss", nv(15)),
    pussywillow=W("daaliigaay'", "pussywillow", nv(15)),
    willow=W("k'ąy'", "willow (willow bush of any type, NV p. 20)", nv(15)),
    alder=W("k'üh", "alder", nv(15)),
    birch=W("k'įį", "birch", nv(15)),
    cottonwood=W("t'üü", "cottonwood", nv(15)),
    spruce=W("ts'oo", "spruce; tree", nv(15)),
    bough=W("ał", "spruce bough", nv(15)),
    cone=W("ch'ilahdzool'", "spruce cone", nv(15)),
    gum=W("dzee", "gum", nv(15)),
    chewing_gum=W("ts'oo dzee'", "spruce gum for chewing", nv(9)),
    canoe_gum=W("dzee tł'ayh", "spruce gum for birch canoe", nv(9)),
    punk=W("tatnii-tthoo", "wood, punk: wood for smoking skin to make it brown", nv(20)),
)

# Feast, gathering and place words in the dictionary.
CULTURE_WORDS = dict(
    christmas_hook=W("ch'ǫǫ", "Christmas hook (old time: for receiving a gift when suspended in a doorway on the "
                     "end of a stick)", nv(10)),
    holiday=W("dziin shiit choh", "holiday, day of special significance", nv(9)),
    dance=W("ch'idzüh", "a dance", nv(6)),
    song=W("ch'iłiik", "song", nv(17)),
    drum=W("elxal", "a drum, a bell", nv(7)),
    gift=W("dii nsoon", "a gift, any pleasing thing", nv(9)),
    our_words=W("nee'aaneegn'", "our words, dictionary", nv(21)),
    northway=W("Naabia Niign", "Northway village", nv(13)),
    last_tetlin=W("Nahk'adn", "Last Tetlin", nv(11)),
    midway=W("Toochin Mann'", "Midway Lake", nv(12)),
    mansfield=W("Dihthaadn", "Mansfield Village", nv(12)),
    peninsula=W("łdaats'eegn", "peninsula: a specific peninsula located in Tetlin Lake (also sdaats'eegn)", nv(15)),
)

# Church words in the dictionary.
CHURCH_WORDS = dict(
    god=W("T'oodįht'ay", "God, the One Who takes care of everything", nv(9)),
    church=W("T'oodįht'ay xaah hach'uuneltan shyah", "church", nv(5)),
    preacher=W("gįįhee", "missionary, preacher", nv(12)),
    teacher=W("hach'uunehtan", "teacher, preacher", nv(18)),
    cross=W("jiliis", "cross", nv(6)),
    bell=W("deltheel", "bell (also elxal)", nv(3)),
    heaven=W("dagn nan' k'et", "heaven (also degn' nan' k'et, NV p. 13)", nv(9)),
    praying=W("hithahdelxoh", "they are praying (Dinee iin łahtthagn' hithahdelxoh 'All the people are praying')",
              nv(1)),
)

# ------------------------------------------------------------------------------------------ the alphabet
# Letters as the dictionary writes them, each with a word from it (page given). The dictionary has no
# pronunciation guide; the sound notes are short approximations in the app's own words, after the Lower Tanana
# notes in Sky Dodetili. Fields: letter, example, gloss, citation, note.
ALPHABET = [
    ("a", "gah", "rabbit", nv(16), "short a, as in 'father'"),
    ("aa", "saa", "sun", nv(18), "long a: a doubled vowel is long"),
    ("ą", "taatsąą'", "raven", nv(16), "nasal vowel: the hook marks a nasal vowel (also ę, į, ǫ)"),
    ("e", "dineh", "man", nv(12), "a short vowel"),
    ("ee", "deel", "crane", nv(6), "long e"),
    ("i", "dziin", "day", nv(18), "as in 'machine'; ii is long"),
    ("o", "shoh", "bear", nv(2), "as in 'caught'"),
    ("u", "udzih", "caribou", nv(2), "as in 'boot'; uu is long"),
    ("ü", "shyüh", "snow", nv(17), "the dictionary's ü, a vowel of its own"),
    ("'", "tsa'", "beaver", nv(3), "glottal stop, the catch in 'uh-oh'"),
    ("b", "dibee", "sheep", nv(17), "unaspirated, like the p in 'spin'"),
    ("ch", "niichuun", "bull moose", nv(12), "as in 'church'"),
    ("ch'", "ch'aldzeek", "moon", nv(13), "ch with a glottal catch"),
    ("d", "dan", "four", nv(8), "unaspirated, like the t in 'star'"),
    ("dh", "dhüh", "fur", nv(8), "as th in 'the'"),
    ("ddh", "ddhał", "hill", nv(9), "d + th, as in 'add the'"),
    ("dl", "dlaat", "moss", nv(12), "the d + l of 'we'd like'"),
    ("dz", "dziin", "day", nv(18), "as dz in 'adze'"),
    ("g", "gaał", "snare", nv(17), "unaspirated g"),
    ("gn", "diniign", "moose", nv(12), "at the end of a word: the ng of 'sing'"),
    ("h", "haniign", "creek", nv(6), "as in 'half'"),
    ("j", "jign", "blueberries", nv(3), "as in 'judge'"),
    ("k", "kün'", "fire", nv(8), "aspirated k"),
    ("k'", "k'oh", "cloud", nv(13), "k with a glottal catch"),
    ("l", "łaakey", "two", nv(19), "the barred ł is a breathy, voiceless l; plain l as in 'leaf' (deltal 'red')"),
    ("m", "manh", "lake", nv(13), "as in 'moon'"),
    ("n", "nan'", "ground, land", nv(9), "as in English"),
    ("s", "san'", "star", nv(13), "as in 'sea'"),
    ("sh", "shiin", "summer", nv(18), "as in 'sharp'"),
    ("shy", "shyah", "house", nv(10), "the dictionary writes shy for a sh made with the tongue raised"),
    ("t", "taagn", "three", nv(18), "aspirated t"),
    ("t'", "t'üü", "cottonwood", nv(15), "t with a glottal catch"),
    ("th", "thaay", "coarse snow", nv(17), "as th in 'think'"),
    ("tł'", "tł'oh", "grass", nv(9), "t that ends as ł, with a glottal catch"),
    ("ts", "tsa'", "beaver", nv(3), "as ts in 'cats'"),
    ("ts'", "ts'iit", "porcupine", nv(2), "ts with a glottal catch"),
    ("tth", "tthak", "fence", nv(8), "t + th"),
    ("x", "xay", "winter", nv(19), "a rasping sound at the back of the mouth"),
    ("y", "dayh", "spruce grouse", nv(3), "as in 'you'"),
]
ALPHABET = [(a, u(ex), g, p, n) for a, ex, g, p, n in ALPHABET]


def all_words() -> list[dict]:
    """Every word dict in this module (moons, days, moon, sun, season, sky, harvest, animal and culture words)."""
    out = []
    for m in MOONS + [LEAP]:
        out.append(dict(ut=m["ut"], gloss=f"{m['greg']}: {m['lit']}", src=m["src"], status=m["status"],
                        how=m["how"], lit=None, reading=m["reading"]))
        for a, g in m["alt"]:
            gl, _, src = g.rpartition(" (")
            out.append(dict(ut=a, gloss=f"{m['greg']}: {gl} (another of McKennan's names)", src=src.rstrip(")"),
                            status="attested", how="", lit=None, reading=""))
        out.append(dict(ut=m["mck"], gloss=f"{m['greg']}: McKennan's recorded name", src=m["mck_src"],
                        status="attested", how="", lit=None, reading=""))
    out += WEEKDAYS + list(MOON_WORDS.values()) + list(SUN_WORDS.values()) + list(SEASONS.values())
    out += list(SEASONS_OTHER.values()) + list(CHURCH_WORDS.values())
    out += list(SKY_WORDS.values()) + list(HARVEST_WORDS.values()) + list(ANIMAL_WORDS.values())
    out += list(PLANT_WORDS.values())
    out += list(CULTURE_WORDS.values())
    return [w for w in out if w["ut"]]


def unique_words() -> list[dict]:
    seen, out = set(), []
    for w in all_words():
        k = (w["ut"], w["gloss"])
        if k not in seen:
            seen.add(k)
            out.append(w)
    return out


def all_strings() -> list[str]:
    """Every Upper Tanana string in this module (used by the spelling checks in the tests)."""
    return [w["ut"] for w in all_words()] + [a[1] for a in ALPHABET]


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
PARTS = {m["ut"]: m["parts"] for m in MOONS + [LEAP]}
PARTS.update({
    WEEKDAYS[0]["ut"]: [("ch'ittheh", nv(8)), ("dziin", nv(18))],
    WEEKDAYS[1]["ut"]: [("łaakey", nv(19)), ("dziin", nv(18))],
    WEEKDAYS[2]["ut"]: [("taagn", nv(18)), ("dziin", nv(18))],
    WEEKDAYS[3]["ut"]: [("dan", nv(8)), ("dziin", nv(18))],
    WEEKDAYS[4]["ut"]: [("ahts'ąy", nv(8)), ("dziin", nv(18))],
    WEEKDAYS[5]["ut"]: [("dziin", nv(18)), ("ts'ą'", nv(19)), ("dzeenh ts'ę' dzeen", "MT lexicon l. 7411")],
    WEEKDAYS[6]["ut"]: [("dziin shiit choh", nv(9)), ("dranhyit", "LTDD p. 164")],
    MOON_WORDS["new"]["ut"]: [("ch'aldzeek", nv(13)), ("kol", nv(13))],
    _NARROW["ut"]: [("ch'aldzeek", nv(13)), ("hǫǫts'eek", vs(7))],
    _FAT["ut"]: [("ch'aldzeek", nv(13)), ("elk'aa", vb(6))],
    _SMALL["ut"]: [("ch'aldzeek", nv(13)), ("hǫǫtsuul", vs(7))],
    MOON_WORDS["full"]["ut"]: [("ch'aldzeek", nv(13)), ("tatnelts'ak", vs(7))],
})
PARTS = {k: [(u(a), b) for a, b in v] for k, v in PARTS.items()}


# Sky Moons starts the week on Sunday: Day 1 is Sunday and Day 7 is Saturday. The list above is written Monday
# first, as the sources count; each name stays with its own weekday, and only the order and numbers change.
WEEKDAYS = [WEEKDAYS[6]] + WEEKDAYS[:6]
for _n, _w in enumerate(WEEKDAYS, 1):
    _w["n"] = _n
