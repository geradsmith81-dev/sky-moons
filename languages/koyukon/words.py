# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Koyukon Dene words used by Sky Dołt'ol, with their sources and their standing.

Source of the Koyukon forms:
  * Jules Jetté and Eliza Jones, Koyukon Athabaskan Dictionary, edited by James Kari (Alaska Native Language
    Center, 2000; PDF of 2012). Cited as "KAD p. N" with the dictionary's printed page (the main entry, or the
    page the English-to-Koyukon index gives). Every form below was read from the page images of the PDF, not from
    its OCR text, with the dictionary's barred l (ł), barred u (ʉ), the circumflex h (ĥ) and its capitals as
    printed. Dialect labels are the dictionary's: L Lower (Nulato, Kaltag), C Central (Galena, Koyukuk, Huslia,
    Ruby), U Upper (Tanana, Rampart, Stevens Village), Utb the Toklat-Bearpaw (Kantishna) subdialect.
  * Quotations marked "-JJ" in the dictionary are Jules Jetté's (c. 1898-1927), many from his manuscript "On
    the Time Reckoning of the Ten'a" (1909); "-EJ" are Eliza Jones's; "-JKw" are the editors'.

The month names are attested: the dictionary gives Jetté's traditional lunar calendar of sixteen months, twelve
used every year and four embolismal (intercalary) months, "one for each season of the year", one of which is
added when needed (KAD p. 739). Months beginning Benenh or Menenh are 'the month during which ...' (-nenh
'during the month of', KAD p. 470; L m for CU b); months ending Zo'ʉ or Noghe' are 'X's month' (-zo' 'the month
of, moon of', KAD p. 739; -noghe' 'month', lit. 'eye', KAD p. 487).

Following Gerad Smith's instruction, a form the dictionary lacks would be built from attested Koyukon words by
the grammar and word-formation patterns of the Lower Tanana Dene Dictionary (Kari 2024; "LTDD"). Almost every
word the app needs is in the Koyukon dictionary, so very few forms are built. Every form carries a status:
  * "attested"  the form is written in the dictionary at the page given, with the gloss given there;
  * "composed"  a phrase made only of attested Koyukon words, put together by this app. Needs checking;
  * "derived"   a use the dictionary does not give (an attested word applied by the app to a new meaning, after a
                Lower Tanana pattern). ``how`` says how. A proposal only, to be checked with speakers.

Spelling is the dictionary's, in Unicode NFC, with the straight apostrophe ' for the glottal stop and U+0289 ʉ for
the barred u.
"""
from __future__ import annotations

import unicodedata

SOURCE = "Jetté and Jones, Koyukon Athabaskan Dictionary (2000)"
SOURCE_SHORT = "KAD"

STATUS_LABEL = {"attested": "attested",
                "composed": "phrase composed by the app from attested Koyukon words: check with speakers",
                "derived": "use derived by the app from Lower Tanana patterns: check with speakers"}


def u(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def W(ky: str, gloss: str, src: str = "", status: str = "attested", how: str = "", lit: str | None = None,
      reading: str = "") -> dict:
    """One word or phrase with its source. ``reading``: a note on letters that could not be read clearly."""
    return dict(ut=u(ky), gloss=gloss, src=src, status=status, how=how, lit=lit, reading=reading)


def kad(*pages) -> str:
    """'KAD p. 470' or 'KAD pp. 470, 502'."""
    if len(pages) == 1:
        return f"{SOURCE_SHORT} p. {pages[0]}"
    return f"{SOURCE_SHORT} pp. " + ", ".join(str(p) for p in pages)


def ref(w: dict) -> str:
    """'KAD p. 470', or 'not in the dictionary'."""
    return w.get("src") or "not in the dictionary"


# ----------------------------------------------------------------------------------------------- moons
# Jetté's sixteen months in the order of his cycle (m01 .. m16), as numbered in the dictionary. m02, m06, m11 and
# m16 are the embolismal months, one for each season; the other twelve are used every year. The first month
# "includes the winter solstice, and is the first in the cycle" (KAD p. 470): the Koyukon year begins at the
# winter solstice (huyh kk'aatl'ot 'winter solstice, the new year', KAD p. 276).
# Fields: key, ut (the main name), short (English label on the wheel), lit (the dictionary's literal translation),
# greg (the dictionary's Gregorian month), month (the month the subsistence notes are filed under), src, alt
# ((form, gloss and source) pairs: other names for the same month), season, motif, notes ((text, source)), emb.
def _moon(key, ky, short, lit, greg, month, src, season, motif, notes, alt=(), emb=False, how=""):
    return dict(key=key, ut=u(ky), short=short, lit=lit, greg=greg, month=month, src=src, status="attested",
                how=how, parts=[], season=season, motif=motif, notes=notes,
                alt=[(u(a), b) for a, b in alt], reading="", emb=emb)


EMB_NOTE = ("One of Jetté's four embolismal months, \"one for each season of the year. Any of these may be inserted "
            "when necessary.\"")

MOONS16 = [
    _moon("m01", "Benenh Nots'eghededeyhdlee", "we gather", "the month during which we gather",
          "December (holds the winter solstice)", 12, kad(470), "winter", "circle",
          [("\"Month of the return from the [winter nomadic] hunt ... includes the winter solstice, and is the first "
            "in the cycle.\" (Jetté)", kad(470)),
           ("\"The midwinter month. Oblivion or darkness is often referred to as 'in the water' ... The sun and moon, "
            "when absent from the sky, are supposed to be under water, at the bottom of the sea, which entirely "
            "surrounds the 'island' on which men live.\" (Jetté, on Benenh Taah K'enet'oye)", kad(502)),
           ("huyh kk'aatl'ot is 'winter solstice, the new year'; dzaanh ledo 'it is the solstice', lit. 'the day is "
            "sitting, staying'.", kad(164, 276)),
           ("Today Be'ooz Kkelyee 'that which has no name' is used for December. Eliza Jones: when the Great Raven "
            "took back the moon and sun, he tore the moon into 12 parts and threw them out the smokehole, naming "
            "each month; he heard the thief returning before he could name the last, \"so he quickly named it "
            "Be'ooz Kkelyee\".", kad(728))],
          alt=[("Benenh Taah K'enet'oye", "the month that the sun shines underwater (KAD p. 502)"),
               ("Benenh Taah Hool'one", "the month that time passes underwater (KAD p. 502)"),
               ("Benenh Taah Hʉlege", "the month that time stays under the water (KAD p. 502)"),
               ("Hʉyh Needze Le'one", "compact object at the middle of winter (KAD p. 276)"),
               ("Hʉyh Kk'aatl'ot Le'one", "compact object at the far end of winter (KAD p. 276)"),
               ("Be'ooz Kkelyee", "December in the modern calendar, lit. 'that which has no name' (KAD p. 728)"),
               ("Denaahʉto' Menenh Hooldlaanee", "L, December in the modern calendar, lit. 'the month our Father "
                "was born'; not a month of the traditional calendar (KAD p. 378)")]),
    _moon("m02", "Benenh Neełkk'aadzaanhyedelaayee", "days separated", "the month in which the days are separated",
          "January (embolismal)", 1, kad(164), "winter", "three_figures",
          [("\"Month of lengthening days.... Embolismal, 2nd in the cycle. Its name would rather suggest the 1st "
            "month, or month of the winter solstice, but during this, the lengthening of the days though real, is "
            "hardly noticeable ... the primitive meaning is evidently 'parted', the month containing the dividing "
            "point between shortening and lengthening days.\" (Jetté)", kad(164)),
           ("Menenh Tleeteey Hehʉl'eey, \"Month of the return to the outdoor life. Second in the cycle, and "
            "embolismal.... After the midwinter celebrations [during solstice], the natives linger in their winter "
            "villages for a short time, and resume their nomadic existence.\" (Jetté)", kad(27)),
           (EMB_NOTE, kad(739))],
          alt=[("Benenh Neełts'aanodzaanhdelaayee", "U form (KAD p. 164)"),
               ("Neełkk'aa Nodzaanhłaalyo", "L form (KAD p. 164)"),
               ("Menenh Tleeteey Hehʉl'eey", "that month in which one gets accustomed to the outdoors, around "
                "January-February; also second and embolismal (KAD p. 27)")],
          emb=True),
    _moon("m03", "Telel Zo'ʉ", "eagle", "month of the eagle", "February", 2, kad(416), "winter", "figure_a",
          [("L. telele is the golden eagle, lit. 'that which floats off'.", kad(416)),
           ("Ełts'eeyh Zo'ʉ 'wind month' is \"An obsolete term, now replaced by Telel Zo', designating the moon "
            "which begins after the winter solstice, and corresponding partly to January.\" (Jetté)", kad(671))],
          alt=[("Ełts'eeyh Zo'ʉ", "wind month; obsolete, about late January through February (KAD p. 671)")]),
    _moon("m04", "Kk'olkk'eey Zo'ʉ", "hawk", "month of the hawk", "March", 3, kad(353), "spring", "figure_b",
          [("The fourth month of the cycle.", kad(353))]),
    _moon("m05", "Dets'en Zo'ʉ", "geese", "moon of the geese, or of the birds", "April", 4, kad(664), "spring",
          "figure_c",
          [("\"Moon of the geese, or of the birds, the fifth month in the Ten'a series of 16, during which the "
            "migratory birds return to Alaska, commonly called Ggaagge Zo'ʉ.\" (Jetté)", kad(664)),
           ("Jetté noted that in most years this moon \"does not reach as far as April 28th, or the usual date of "
            "the\" return of the geese; \"the natives meet this objection by saying that the geese used to come "
            "earlier than they do now\".", kad(198, 199)),
           ("Ggaagge Zo'ʉ: Jetté took it as 'bird month'; Eliza Jones translates it 'beaver month'.", kad(198))],
          alt=[("Ggaagge Zo'ʉ", "bird month (Jetté) or beaver month (Eliza Jones) (KAD p. 198)"),
               ("Hʉtenh Zo'ʉ", "April in the modern calendar, lit. 'crusted snow month' (KAD p. 510)"),
               ("Menenh Nok'ent'ʉghee", "April in the modern calendar (KAD p. 559)")]),
    _moon("m06", "Menenh Tohʉdelegee", "thawing", "month of the thawing", "May (embolismal)", 5, kad(401),
          "late_spring", "figure_d",
          [("\"'month of the thawing'... the breaking of the river ice. The ice usually breaks between May 7 and "
            "May 27: this month is embolismal, and the sixth in the cycle.\" (Jetté)", kad(401)),
           ("Jetté: when the thawing, the breaking of the river and the launching of canoes \"actually take place "
            "during the same moon, this is called Benenh Tots'eeyhleyaayee and the embolismal 6th is omitted. But "
            "when a new moon occurs between the breaking of the river and the launching of the canoes, both the 6th "
            "and 7th month are used.\"", kad(658, 659)),
           (EMB_NOTE, kad(739))],
          alt=[("Benenh Łoo Tedaaghee", "month of the breaking of the (river) ice (KAD pp. 113, 470)")],
          emb=True),
    _moon("m07", "Benenh Tots'eeyhleyaayee", "canoes", "month (we) put canoes in the water", "May", 5, kad(658),
          "late_spring", "figure_e",
          [("\"The seventh month of the cycle.\" (Jetté)", kad(658))]),
    _moon("m08", "Benenh K'et'on' Nełyaaghee", "leaves grow", "month of the growth of leaves",
          "late May to June", 6, kad(698), "summer", "summer_sled",
          [("\"Month of the growth of leaves, commonly May 20 - June 20 or thereabout .... This month is the 8th in "
            "the complete cycle of sixteen, beginning with the winter solstice, and comprising four embolismal "
            "months.\" (Jetté)", kad(698))],
          alt=[("Menenh K'et'on' Nełyaayee", "another spelling (KAD p. 698)"),
               ("Menenh Hʉdenyaaghee", "C, June in the modern calendar, lit. 'month that everything grows' "
                "(KAD p. 698)")]),
    _moon("m09", "Ggaał Noghe'", "king salmon", "king salmon month", "June", 6, kad(487), "summer", "five_figures",
          [("\"The month of the king salmon, chinook salmon. The ninth in the complete series of sixteen: it must "
            "include the beginning of the king salmon run, and consequently the last days in June or the first ones "
            "in July, the thickest of the run being about the time of the summer neap tide.\" (Jetté)", kad(487)),
           ("\"The four summer months, including one embolismal, and the first autumn-month, regularly end in "
            "-noghe'\", 'eye', \"implying the assimilation of the moon to an eye\". (Jetté)", kad(487))],
          alt=[("Ggaał Zo'ʉ", "king salmon month (KAD pp. 199, 487)")]),
    _moon("m10", "Noolaaghe Noghe'", "dog salmon", "dog salmon month", "July", 7, kad(381), "summer", "yaachox",
          [("noolaaghe is the summer-running dog salmon, chum salmon, lit. 'island swimmer'. Nulato is Noolaaghe "
            "Doh, lit. 'preceding the dog salmon', i.e. fish camp for dog salmon.", kad(381))],
          alt=[("Noolaaghe Zo'ʉ", "dog salmon month (KAD p. 381)"),
               ("Menenh Tok'eggoyhk'ʉhdelaayee", "July in the modern calendar, lit. 'the month they (aquatic "
                "birds) put their young in the water'; not recorded by Jetté (KAD p. 214)")]),
    _moon("m11", "Saanlaagh Noghe'", "silver salmon", "month of the silver salmon", "August (embolismal)", 8,
          kad(381), "summer", "forked",
          [("\"Eleventh in the series of 16: it is embolismal and used only when an intercalary month is needed "
            "during the summer season.\" (Jetté)", kad(381)),
           (EMB_NOTE, kad(739))],
          alt=[("Saanlaagh Zo'ʉ", "CU, month of the silver salmon (KAD p. 381)"),
               ("Menenh Nok'et'on'dedaaghee", "L, August in the modern calendar, lit. 'month in which the leaves "
                "fall' (KAD p. 553)")],
          emb=True),
    _moon("m12", "Nołdlaagh Noghe'", "fall salmon", "fall salmon month", "September", 9, kad(381), "fall",
          "raven_box",
          [("\"... It is the 12th month in the complete series of 16, and generally follows the noolaaghe noghe', "
            "except when the saanlaaghe noghe' has been intercalated after this latter. It begins in our August, "
            "and ends in September.\" (Jetté)", kad(381)),
           ("nołdlaaghe is the fall-run chum or dog salmon, \"locally called 'chinook salmon'\".", kad(381))],
          alt=[("Nołdlaagh Zo'ʉ", "fall salmon month (KAD p. 381)")]),
    _moon("m13", "Hʉyts'en' Lookk'e Noghe'", "fall fish", "fall fish month", "September", 9, kad(420), "fall",
          "figure_a",
          [("\"The ordinary whitefish succeeds the salmon in the order of catch; though it remains all year round in "
            "the Alaskan streams, it is here alluded to under the name 'autumn fish', because in the fall it becomes "
            "again the main constituent of the catch.\" (Jetté)", kad(420))]),
    _moon("m14", "Benenh Dedeteeyee", "freezing", "month of the freezing (of the Yukon River)", "October", 10,
          kad(511), "fall", "winter_sled",
          [("\"Month of the freezing, (of the Yukon River) .... The freezing occurs regularly between October 12 and "
            "November 12, hence the month nearly corresponds to October.\" (Jetté)", kad(511))],
          alt=[("Benenh Totl'eetl-'edeghee", "month during which thin ice runs in the water, \"month of the first "
                "ice\" (KAD p. 596)")]),
    _moon("m15", "Benenh K'ets'ooneelaa'ee", "trapping", "month when something is caught", "November", 11,
          kad(378), "winter", "figure_b",
          [("\"Month of the trapping, corresponding nearly to November ... the 15th month in the cycle.\" (Jetté)",
            kad(378)),
           ("Sooge Zo' \"generally corresponds to the latter part of October ... [and] the greater part of November, "
            "and is the time when the marten is in its best fur.\" (Jetté)", kad(746)),
           ("Menenh Yoonłe Sedeyhdle, \"Month of the start for the seacoast. 15th or 16th in the cycle. Term used "
            "only in the Central [Lower] dialect (Nulato, Kaltag, and the Lower Koyukuk).\" Trading fairs with the "
            "Eskimo of the coast and the Selawik and Kobuk rivers were held in alternate years, and \"the start for "
            "these trading 'socials' is made during the latter half of November or first half of December.\" "
            "(Jetté)", kad(467))],
          alt=[("Sooge Zo'", "marten month, November (KAD p. 746)"),
               ("Menenh Yoonłe Sedeyhdle", "L, month of the start for the seacoast, late November to early "
                "December (KAD p. 467)")]),
    _moon("m16", "Benenh Ĥaał Etl'ok'eghelyaaghee", "marten at the traps",
          "the month during which something (marten) rubs its buttocks against the traps", "early December "
          "(embolismal)", 12, kad(280), "winter", "figure_c",
          [("\"Month of the interruption in trapping. Embolismal, 16th and last in the series.... Natives claim that "
            "during this moon the marten does not take the bait: it comes to the trap, walks around it, dungs "
            "there, but does not go into it.\" (Jetté)", kad(280)),
           (EMB_NOTE, kad(739))],
          emb=True),
]

BY_KEY = {m["key"]: m for m in MOONS16}
EMBOLISMAL = [m["key"] for m in MOONS16 if m["emb"]]              # m02, m06, m11, m16: one for each season
COMMON_ORDER = [m["key"] for m in MOONS16 if not m["emb"]]        # the twelve months used every year
MOONS = [BY_KEY[k] for k in COMMON_ORDER]
LEAP_ORDER = [m["key"] for m in MOONS16]                           # all sixteen, in Jetté's order
SOLSTICE_KEY = "m01"
SPRING_KEY = "m04"
WARM = {"m08", "m09", "m10", "m11"}     # the four warm moons of the rock-art pairing (decoration)


def order_with(emb: str | None) -> list:
    """The year's moon keys: the twelve regular months, with the embolismal month ``emb`` in its place."""
    if emb is None:
        return list(COMMON_ORDER)
    return [k for k in LEAP_ORDER if k in COMMON_ORDER or k == emb]


# Where each regular month falls, for choosing the embolismal month in a year of thirteen moons (lunar.py). Each
# target is a day that the named month should hold, from Jetté's descriptions in the dictionary; the weight says
# how firmly Jetté ties the month to it. The rule that uses them is the app's (see lunar.py).
TARGETS = {
    "m03": ((2, 10), 1, "the eagle month, February (KAD p. 416)"),
    "m04": ((3, 15), 1, "the hawk month, March (KAD p. 353)"),
    "m05": ((4, 20), 1, "the geese month, April (KAD p. 664)"),
    "m07": ((5, 24), 2, "canoes are launched soon after the river ice breaks, 7-27 May (KAD pp. 401, 658-659)"),
    "m08": ((6, 5), 1, "the leaves grow, \"commonly May 20 - June 20\" (KAD p. 698)"),
    "m09": ((6, 28), 2, "\"it must include the beginning of the king salmon run ... the last days in June or the "
                        "first ones in July\" (KAD p. 487)"),
    "m10": ((7, 20), 1, "the dog salmon month, July (KAD p. 381)"),
    "m12": ((9, 1), 1, "\"It begins in our August, and ends in September\" (KAD p. 381)"),
    "m13": ((9, 25), 1, "the fall fish month, September (KAD p. 420)"),
    "m14": ((10, 25), 2, "the Yukon freezes \"between October 12 and November 12\" (KAD p. 511)"),
    "m15": ((11, 15), 1, "the trapping month, \"corresponding nearly to November\" (KAD p. 378)"),
}

# ------------------------------------------------------------------------------------------------ days
# Days of the week, Monday first. All seven are in the dictionary; most are built on dzaanh 'day' and Dzaanh
# Yeet 'Sunday', lit. 'in the day'. Thursday and Friday name the Friday fast from meat.
WEEKDAYS = [
    dict(n=1, eng="Monday", **W("Dzaanh Tl'oghʉnh", "Monday", kad(164), lit="after the day (Sunday)",
         how="Also Dzaanh Yeet Kk'odon Denh, Dzaanh Yeet Hʉkk'odone (KAD p. 164).")),
    dict(n=2, eng="Tuesday", **W("Dzaanh Tl'oghʉnh Neteehdenh", "Tuesday", kad(164),
         lit="two days after the day")),
    dict(n=3, eng="Wednesday", **W("Dzaanh Dotʉkk'ʉt", "Wednesday", kad(164), lit="between the days",
         how="C. dzaanh dotʉkk'ʉt is also 'week'.")),
    dict(n=4, eng="Thursday", **W("Nelaan Ts'ełon Hʉts'e Kk'odone", "Thursday", kad(287),
         lit="previous to the day we don't eat meat")),
    dict(n=5, eng="Friday", **W("Nelaan Ts'ełon De Dzaanh", "Friday", kad(287),
         lit="that day when we do not eat meat")),
    dict(n=6, eng="Saturday", **W("Dzaanhts'e Dzaanh", "Saturday", kad(164), lit="day toward the day (Sunday)")),
    dict(n=7, eng="Sunday", **W("Dzaanh Yeet", "Sunday", kad(164), lit="in the day")),
]

# ----------------------------------------------------------------------------------------------- moon
# The dictionary's words for the moon and its phases. The app uses each for the phases its gloss names; where
# it uses an attested word for a phase the gloss does not name, the form is marked "derived" and ``how`` says so.
_WANES = W("nonoletl'et", "it (the moon) wanes", kad(602))
_HALF = W("k'ekk'eł enok'ełelaat", "it is half moon again", kad(377), lit="sth. became half of sth. again")
_SHINING = W("k'edołt'oł", "it (moon) is shining, there is moonlight: used here for the growing moon", kad(550),
             "derived", "Attested as k'edołt'oł 'it (moon) is shining, there is moonlight' (progressive, KAD p. 550). "
             "The dictionary has no word for the gibbous moon; the app uses this one between the half and the "
             "full moon, as Lower Tanana describes the growing moon by its light (LTDD p. 55). Check with speakers.")
MOON_WORDS = dict(
    moon=W("dołt'ol", "moon", kad(550), how="Also dołt'ole; \"expressing the moving of a fiery object\" (Jetté)."),
    sun_moon=W("no'oy", "L sun, moon", kad(53), lit="compact object that moves"),
    night_sun=W("tledaał zo'ʉ", "L moon", kad(739), lit="night sun"),
    night_sun_u=W("tetl zo'", "Utb moon", kad(514), lit="night sun"),
    night_sun_l=W("tlede no'oy", "L moon", kad(514)),
    month=W("-zo', zo'ʉ", "the month of, moon of (the possessed form of so 'sun')", kad(739)),
    month_eye=W("-noghe'", "month, lit. 'eye': the four summer months and the first autumn month end in -noghe'",
                kad(487)),
    during=W("-nenh", "during the month of (Benenh, Menenh 'during its month')", kad(470)),
    new=W("k'edotlt'ole", "the moon is not out", kad(550)),
    waxing=W("nok'edeelt'onh", "it is shining again, there is a new moon", kad(550)),
    half=_HALF,
    waxing_gibbous=_SHINING,
    full=W("kk'aanok'enaalyonh", "the moon is full", kad(698), lit="sth. has grown to completeness again"),
    quarter=W("taaghe kk'aanok'enaalyonh", "there is a quarter moon", kad(698),
              lit="sth. has finished growing in the water (under clouds) again"),
    waning_gibbous=_WANES,
    last_half=_WANES,
    waning_crescent=_WANES,
    rising=W("hok'edełt'oyh", "it (moon) is rising", kad(551)),
    eclipse=W("yot'e k'edegheełt'onh", "it (moon) has eclipsed", kad(550)),
    moon_dog=W("dołt'ol leege", "star near the moon", kad(550), lit="the moon's dog"),
    man_in_moon=W("dołt'ol yee denaa", "the man in the moon", kad(550)),
)

SUN_WORDS = dict(
    sun=W("so", "sun; the month of (in month names)", kad(739)),
    day_sun=W("dzaan zo'ʉ", "L sun", kad(739), lit="day sun"),
    today=W("dzaanh", "day, daytime, daylight", kad(162)),
    night=W("tlede", "night, last night", kad(576)),
    evening=W("heł", "evening, dusk", kad(234)),
    year=W("hʉyh", "year; winter", kad(276)),
    new_year=W("hʉyh kk'aatl'ot", "winter solstice, the new year", kad(276)),
    solstice=W("dzaanh ledo", "it is the solstice", kad(164), lit="the day is sitting, staying"),
    week=W("dzaanh dotʉkk'ʉt", "C week", kad(164), lit="between the days"),
    holiday=W("dzaanh hʉkʉh", "holiday, feast day", kad(164), lit="big day"),
    calendar=W("bogho dzaanh dodeteelee", "circular wooden calendar", kad(164)),
)

# --------------------------------------------------------------------------------------------- seasons
SEASONS = {
    "winter": W("hʉyh", "winter", kad(276)),
    "spring": W("sonot", "early spring, when thawing begins", kad(739), lit="presaging the sun"),
    "late_spring": W("hʉlookk'ʉt", "late spring, at breakup", kad(418)),
    "summer": W("saanh", "summer", kad(725)),
    "fall": W("hʉyts'en'", "fall, autumn", kad(277)),
}
SEASONS_OTHER = dict(
    autumn=W("naaheloo", "autumn, fall", kad(418)),
    solstice_game=W("nodzaanhts'ooggaat ts'en'", "winter solstice string game", kad(164),
                    lit="the way we stab at the day again"),
)

# ------------------------------------------------------------------------------------------ weather and sky
SKY_WORDS = dict(
    star=W("tloon'", "star", kad(585)),
    aurora=W("yo yekkoyh", "aurora borealis, northern lights", kad(333)),
    aurora2=W("hʉmaah", "northern lights", kad(78)),
    snow=W("tseetl", "snow, fallen snow on the ground", kad(626)),
    ice=W("tenh", "ice, sheet of ice", kad(509)),
    ice_blocks=W("łoo", "detached ice in blocks, slabs", kad(418)),
)

# Harvest, travel and food words, shown on the Subsistence page.
HARVEST_WORDS = dict(
    fishwheel=W("noghebelee", "fishwheel", kad(83)),
    fish_trap=W("taal'one", "CU fishtrap", kad(44), lit="that which is in the water"),
    fishnet=W("taabeeł", "fishnet, gill net", kad(91)),
    snare=W("ggaabeeł", "snare, collar snare", kad(198)),
    trap=W("haał", "CLU trap, deadfall trap (Utb ĥaał)", kad(280)),
    fish_camp=W("saanh kkʉno", "fish camp, smokehouse, summer dwelling", kad(725)),
    king_camp=W("ggaał doh", "fish camp for king salmon fishing", kad(137)),
    canoe=W("ts'eeyh", "boat, canoe", kad(658)),
    sled=W("hʉtł", "sled", kad(267)),
    snowshoes=W("oyh", "snowshoes", kad(67)),
    dog=W("łeek", "dog", kad(388)),
    fire=W("kkun'", "fire, firelight, hearth", kad(342)),
)

ANIMAL_WORDS = dict(
    moose=W("deneege", "moose", kad(456)),
    marten=W("sooge", "marten", kad(746)),
    hare=W("ggʉh", "snowshoe hare, 'rabbit'", kad(223)),
    muskrat=W("dzenh", "muskrat", kad(173)),
    goose=W("dets'ene", "goose", kad(664)),
    swan=W("tobaa", "swan", kad(78)),
    eagle=W("telele", "C golden eagle (L telege)", kad(416)),
    king=W("ggaał", "king salmon, chinook salmon", kad(199)),
    chum=W("noolaaghe", "CU summer-running dog salmon, chum salmon", kad(381), lit="island swimmer"),
    fall_chum=W("nołdlaaghe", "fall-run chum or dog salmon", kad(381)),
    whitefish=W("łookk'e", "whitefish (any kind); fish", kad(419)),
    sheefish=W("ledlaaghe", "sheefish, inconnu", kad(381)),
    pike=W("k'oolkkoye", "northern pike", kad(345)),
)

PLANT_WORDS = dict(
    lowbush=W("netl'et", "lowbush cranberry", kad(602)),
    highbush=W("donaaldloye", "highbush cranberry", kad(407)),
    salmonberry=W("kkotl", "salmonberry, cloudberry", kad(340)),
    birch_sap=W("kk'eeyh too'", "birch sap", kad(533)),
    cottonwood_sap=W("t'eghel too'", "cottonwood sap", kad(533)),
    spruce=W("ts'ebaa", "spruce, spruce tree, spruce forest", kad(77)),
)

CULTURE_WORDS = dict(
    stick_dance=W("heeyo", "memorial feast, Stick Dance, stick dance pole", kad(281)),
    feast=W("tsaaye", "tea; feast, memorial potlatch", kad(620)),
    nulato=W("Noolaaghe Doh", "Nulato", kad(381), lit="preceding the dog salmon, i.e. fish camp for dog salmon"),
    kaltag=W("Ggaał Doh", "Kaltag, village on the lower Yukon", kad(200)),
    huslia=W("Ts'aateyhdenaade kk'onh Denh", "Huslia (village)", kad(364)),
    tanana=W("Noochu Loghoyet", "Tanana village", kad(491)),
    yukon=W("Yookkene", "Yukon River", kad(715)),
)

# Church words in the dictionary. Many are Catholic: the Jesuits worked at Nulato from 1887-88, and Jetté was one
# of them.
CHURCH_WORDS = dict(
    god=W("Denaahʉto'", "God", kad(518)),
    christmas=W("Christ Hoolaanh De Dzaanh", "Christmas", kad(164), lit="the day Christ was born"),
    easter=W("Nogheedeno' De Dzaanh", "Easter", kad(483)),
    easter_sunday=W("Baasge Dzaanh Yeet", "Easter Sunday", kad(87)),
    palm_sunday=W("Eł Dzaanhyeet", "Palm Sunday", kad(35)),
    sunday=W("Dzaanh Yeet", "Sunday", kad(164), lit="in the day"),
    friday=W("Nelaan Ts'ełon De Dzaanh", "Friday", kad(287), lit="that day when we do not eat meat"),
    holiday=W("dzaanh hʉkʉh", "holiday, feast day", kad(164), lit="big day"),
    cross=W("k'edzogh ledoyee", "cross, crucifix", kad(175)),
    rosary=W("neldel tl'ooł", "rosary", kad(120)),
    priest=W("hʉkk'ʉgh nok'enłtenee", "Catholic priest", kad(522)),
    confession=W("edʉgh nots'ehʉlnek ts'en'", "confession, in the Roman Catholic Church", kad(464)),
    december=W("Denaahʉto' Menenh Hooldlaanee", "L December", kad(378), lit="the month our Father was born"),
)

# ------------------------------------------------------------------------------------------ the alphabet
# Letters as the dictionary writes them, each with a word from it (page given). The sound notes are short
# summaries of Patrick Marlow's "Koyukon Sound System and Orthography" (KAD pp. lxvi-lxxi), in the app's words.
_SND = "KAD pp. lxvi-lxxi"
ALPHABET = [
    ("a", "Dzaanh", "day", kad(164), "only in aa in this list: see aa"),
    ("aa", "saanh", "summer", kad(725), "a full vowel between the a of 'bad' and the a of 'father'"),
    ("e", "tenh", "ice", kad(509), "a short (reduced) vowel"),
    ("ee", "deneege", "moose", kad(456), "a full vowel, as in 'see'; like 'they' next to gg, kk, gh, h or '"),
    ("o", "dołt'ol", "moon", kad(550), "a full vowel, as in 'caught'"),
    ("oo", "tloon'", "star", kad(585), "a full vowel, as in 'boot'"),
    ("ʉ", "hʉyh", "winter, year", kad(276), "barred u, a short vowel of the Central and Lower dialects"),
    ("'", "no'oy", "sun, moon", kad(53), "glottal stop, the catch in 'uh-oh'"),
    ("b", "Benenh", "during its month", kad(470), "like the p of 'spy' (Lower Koyukon often has m: Menenh)"),
    ("d", "Dets'en Zo'ʉ", "geese month", kad(664), "like the t of 'stop'"),
    ("dl", "nołdlaaghe", "fall chum salmon", kad(381), "a d released past the sides of the tongue"),
    ("dz", "dzenh", "muskrat", kad(173), "as dz in 'adze', unvoiced"),
    ("g", "deneege", "moose", kad(456), "like the k of 'sky'"),
    ("gg", "ggaał", "king salmon", kad(199), "a k-like stop further back in the mouth"),
    ("gh", "noghebelee", "fishwheel", kad(83), "a voiced sound at the back of the mouth, like French r"),
    ("h", "hʉtł", "sled", kad(267), "a rasping sound at the back of the mouth, as in German 'Buch'"),
    ("ĥ", "Benenh Ĥaał Etl'ok'eghelyaaghee", "marten-at-the-traps month", kad(280),
     "the plain h of 'hurry' (the dictionary's new letter; elsewhere written h)"),
    ("k", "Kk'olkk'eey Zo'ʉ", "hawk month", kad(353), "only in kk and kk' in this list"),
    ("k'", "k'edzogh ledoyee", "cross", kad(175), "k with a glottal 'pop'"),
    ("kk", "kkun'", "fire", kad(342), "an aspirated k at the back of the mouth"),
    ("kk'", "kk'eeyh too'", "birch sap", kad(533), "kk with a glottal 'pop'"),
    ("l", "telele", "golden eagle", kad(416), "a voiced l with strong friction"),
    ("ł", "łeek", "dog", kad(388), "barred l: a voiceless l, air past the sides of the tongue"),
    ("n", "Noolaaghe Doh", "Nulato", kad(381), "as in 'name'"),
    ("nh", "Benenh", "during its month", kad(470), "a voiceless n at the end of a syllable"),
    ("s", "so", "sun", kad(739), "as in 'saw'"),
    ("t", "tenh", "ice", kad(509), "aspirated, as in 'top'"),
    ("t'", "dołt'ol", "moon", kad(550), "t with a glottal 'pop'"),
    ("tl", "tlede", "night", kad(576), "t released as a barred ł"),
    ("tl'", "netl'et", "lowbush cranberry", kad(602), "tl with a glottal 'pop'"),
    ("ts", "tseetl", "snow", kad(626), "as ts in 'cats'"),
    ("ts'", "ts'eeyh", "canoe", kad(658), "ts with a glottal 'pop'"),
    ("y", "yo yekkoyh", "northern lights", kad(333), "as in 'you'"),
    ("yh", "ts'eeyh", "canoe", kad(658), "a voiceless sound made with the middle of the tongue (Upper sh)"),
    ("z", "Zo'ʉ", "the month of", kad(739), "as the s of 'risen'"),
]
ALPHABET = [(a, u(ex), g, p, n) for a, ex, g, p, n in ALPHABET]
SOUND_SOURCE = _SND


def all_words() -> list[dict]:
    """Every word dict in this module (moons, days, moon, sun, season, sky, harvest, animal and culture words)."""
    out = []
    for m in MOONS16:
        out.append(dict(ut=m["ut"], gloss=f"{m['greg']}: {m['lit']}", src=m["src"], status=m["status"],
                        how=m["how"], lit=None, reading=m["reading"]))
        for a, g in m["alt"]:
            gl, _, src = g.rpartition(" (")
            out.append(dict(ut=a, gloss=f"{m['greg']}: {gl or g} (another name for this month)",
                            src=src.rstrip(")") if gl else m["src"], status="attested", how="", lit=None,
                            reading=""))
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
    """Every Koyukon string in this module (used by the spelling checks in the tests)."""
    return [w["ut"] for w in all_words()] + [a[1] for a in ALPHABET]


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def moon(key: str) -> dict:
    return BY_KEY[key]


def gloss(m: dict) -> str:
    """The literal translation in quotes, or the app's short label."""
    return f"'{m['lit']}'" if m.get("lit") else m["short"]


# The attested pieces of every composed or derived form, with their sources.
PARTS = {
    _SHINING["ut"]: [("k'edołt'oł", kad(550)), ("Lower Tanana descriptions of the moon", "LTDD p. 55")],
}
PARTS = {k: [(u(a), b) for a, b in v] for k, v in PARTS.items()}


# Sky Moons starts the week on Sunday: Day 1 is Sunday and Day 7 is Saturday. The list above is written Monday
# first, as the sources count; each name stays with its own weekday, and only the order and numbers change.
WEEKDAYS = [WEEKDAYS[6]] + WEEKDAYS[:6]
for _n, _w in enumerate(WEEKDAYS, 1):
    _w["n"] = _n
