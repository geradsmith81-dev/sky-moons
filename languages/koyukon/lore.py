# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Cultural notes for the pop-ups: Koyukon sky lore, the Moose Creek Bluff paintings, and church history.

Sources: KAD = Jetté and Jones, Koyukon Athabaskan Dictionary (2000), printed page numbers; most notes there are
Jetté's own (marked -JJ in the dictionary), from Nulato and Kokrines, 1898-1927. KAD Introduction = the history of
Koyukon language work in the dictionary's introduction (unnumbered pages). Loyens 1966 = William J. Loyens, The
Changing Culture of the Nulato Koyukon Indians (PhD dissertation, University of Wisconsin, 1966); page ranges are
given where the typescript's page numbers are not all legible. MCB = Gutoski and Smith (eds.) (2026), The
Transformers' Rock Art Panels at Moose Creek Bluff (printed page numbers). Cannon 2021 = Chris M. Cannon, Northern
Dene Astronomical and Sky-Related Knowledge (PhD dissertation, University of Alaska Fairbanks, 2021).
Text in double quotes is quoted from the place given; everything else is a short summary in the app's own words.
"""
from __future__ import annotations

SKY = [
    ("dołt'ol is the moon, a word \"expressing the moving of a fiery object\" (Jetté, KAD p. 550). Jetté: so 'sun' also means 'moon' and 'month'; \"When "
     "meaning moon its synonym is dołt'ole ... When meaning month as a measure of time, it has the synonyms -noghe', "
     "-nenh.\" So the month names end in zo'ʉ 'moon of' or noghe' 'eye of', or begin with Benenh 'the month in "
     "which'.", "KAD pp. 550, 739"),
    ("Lower Koyukon calls the moon tledaał zo'ʉ, Upper Koyukon tetl zo', 'night sun'; dzaan zo'ʉ 'day sun' is the "
     "sun.", "KAD pp. 514, 739"),
    ("\"As it is supposed to move on the surface of the sky, yo kkokk'e; its disappearance is explained by its "
     "penetrating into it.\" So yot'e k'edegheełt'onh 'it (moon) has eclipsed' is built on yot'e 'behind the sky'.",
     "KAD p. 550"),
    ("A sun dog is described as 'the sun has fire burning down its ears'; so elets 'the sun urinates' is said of "
     "sunbeams through damp air, \"taken as a presage of rain or snow\".", "KAD p. 739"),
]

# How the moon and stars were read (Jetté's notes in the dictionary, and Cannon's comparative study).
MOON_SIGNS = [
    ("dołt'ol leege 'the moon's dog' is a star close to the moon. When it goes ahead of the moon (to the observer's "
     "right) it is \"a sign of abundance of game; others take it as a sign of cold weather.\" When it follows the "
     "moon, \"It is a sign of scarcity of game, and starvation, because then the dog goes behind to pick up the "
     "remnants of food which the master has dropped\". Under the moon, it foretells cold.", "KAD p. 550"),
    ("dołt'ol yee denaa 'the man in the moon': \"Dołt'ol yee denaa k'ekoyoo' ghelaal, 'the man in the moon carries "
     "a caul'; the expression alludes to the specks visible around this mysterious being\".", "KAD p. 550"),
    ("Names for the phases of the moon vary widely across the Northern Dene languages: \"the Northern Dene system "
     "is based on describing what that moon looks like\". The dictionary gives Koyukon verbs for the new, waxing, "
     "half, full and waning moon; the app uses them for the phases.", "Cannon 2021; KAD pp. 377, 550, 602, 698"),
    ("Tanacross, Ahtna and Koyukon people read falling stars as a sign of cold weather coming.",
     "Cannon 2021 pp. 403-404"),
]

# The solstice, the months and the year (for the first moon and the 12 and 13 moons page).
SOLSTICE = [
    ("hʉyh kk'aatl'ot 'winter solstice, the new year'. Jetté: the first month \"includes the winter solstice, and "
     "is the first in the cycle.\"", "KAD pp. 276, 470"),
    ("dzaanh ledo 'it is the solstice', lit. 'the day is sitting, staying'.", "KAD p. 164"),
    ("nodzaanhts'ooggaat ts'en', the winter solstice string game, lit. 'the way we are stabbing at the day "
     "again': nodzaanhts'ooggaat 'we are playing a winter solstice string game'.", "KAD pp. 164, 200"),
    ("Jetté on the second month, Benenh Neełkk'aadzaanhyedelaayee, 'the month in which the days are separated': "
     "its name \"would rather suggest the 1st month, or month of the winter solstice\"; \"the primitive meaning "
     "is evidently 'parted', the month containing the dividing point between shortening and lengthening days.\"",
     "KAD p. 164"),
    ("Jetté counts sixteen month names, twelve regular and four embolismal, \"one for each season of the year\". He "
     "does not say how the need for an extra month was judged; the rule in this app is its own (see How it "
     "works).", "KAD p. 739"),
]

ECLIPSE = [
    ("\"The eclipse of the moon is an omen, but people have to 'secure', so to speak, the omen, and must not let it "
     "pass unheeded; otherwise it would become void.\" The upper Koyukon laid a row of dried fish on the river ice "
     "and shot at them from the bank, \"singing meanwhile the eclipse-song\", which \"ensures good hunting and "
     "fishing, for a year or so after the event.\" Among the lower Koyukon the medicine men went to the moon during "
     "the eclipse to secure the game omens.", "KAD p. 550"),
    ("Jetté notes that eclipses are hardly noticed in summer, when the night is as bright as day, so the river is "
     "always frozen when an eclipse is watched.", "KAD p. 550"),
    ("In the Tanana stories Raven brought the sun and the moon out of Grizzly Man's box and released them into "
     "the sky (Tanana Valley, not Koyukon; shown with the rock-art figure).", "MCB p. 432"),
]

# Rock-art motifs (keys as in rockart.MOTIFS). The pairing of motifs with moons is the app's decoration only.
ROCKART = {
    "yaachox": ("The large central figure is read as Yaachox (Big Sky), who pushed up the sky to make the present "
                "earth and brought the first game animals to people.", "MCB pp. 443, 447"),
    "winter_sled": ("Group 1: six figures in a sled with eight tally marks. The authors read the figures as the "
                    "animals of Winter World and the marks as lunar months: \"twelve lunar cycles represented, "
                    "eight\" cold and four warm across the two groups. They argue the vessels are sleds, not boats.",
                    "MCB pp. 339-340, 447-448"),
    "summer_sled": ("Group 2: five figures in a sled with four tally marks, read as the animals of Summer World and "
                    "the four warm lunar months.", "MCB pp. 339-340, 447-448"),
    "circle": ("The circle-and-cross is read as the Traveler standing at the sky, a sign of his protection and of "
               "his place there as a constellation; it frames the bluff as a destination for vision quests.", "MCB pp. 377-378, 444"),
    "raven_box": ("The box-and-V figure is read as Raven coming out of Grizzly Bear Man's box with the sun and "
                  "moon, marking the first eclipses.",
                  "MCB pp. 418-437, 449"),
    "_figures": ("The meaning of the small stick figures is uncertain.", "MCB pp. 448-449"),
    "_place": ("Moose Creek Bluff, Ddheł Edeeniiłeni 'mountain where the current flows against' (Middle Tanana), "
               "marked the approximate border between Lower and Middle Tanana territory. The paintings were made "
               "with red ochre; children were not allowed to approach them until they were prepared.",
               "MCB pp. 195, 260, 414"),
    "_lexicon": ("The Middle Tanana lexicon writes the name Ddheł Edeeniileni, lit. 'mountain that current flows "
                 "against', and notes: \"Yochukh made drawings here\".", "MT lexicon ll. 14268-14271"),
}


def rockart_note(motif: str):
    return ROCKART.get(motif) or ROCKART["_figures"]


# The Catholic mission at Nulato (shown with the Roman Catholic calendar).
CATHOLIC_HISTORY = [
    ("Before the Jesuits, an Oblate, Fr. Séguin, reached Nulato in 1862, Fr. Petitot was there in 1870, and in 1873 "
     "Bishop Clut and Fr. Lecorre came; Lecorre stayed and baptized a number of people. Archbishop Charles Seghers "
     "spent the winter of 1877-78 at Nulato.", "Loyens 1966 pp. 113-118"),
    ("Seghers came back in 1886. \"On November 28, 1886 he was shot to death, by his own white lay companion, at a "
     "place now called Bishop's Mountain\", above Nulato. \"Fr. Tosi arrived in Nulato after break-up in 1887. The "
     "first church was built in 1888\", and Nulato became the Jesuits' base among the Lower and Upper Koyukon.",
     "Loyens 1966 pp. 113-118"),
    ("In 1886-87 Father Robaut went to Anvik and Father Tosi to Nulato; in 1888 the Jesuits founded Holy Cross, "
     "downriver, with a boarding school run by the Sisters of St. Ann from 1889. The Catholic Church was not part of "
     "the Protestant Comity Plan of the mid-1880s.", "Williams 2009 pp. 152, 158"),
    ("Fr. Jules Jetté, S.J., came to Nulato on 11 October 1898. He spent ten years there in all, and his "
     "manuscripts are the core of the Koyukon Athabaskan Dictionary; he died at Akulurak in 1927.",
     "Loyens 1966 pp. 113-118"),
    ("The Sisters of St. Ann opened a school at Nulato in 1899.", "Loyens 1966 pp. 8-13; Williams 2009 p. 159"),
    ("Archdeacon Hudson Stuck, an Episcopalian friend of Jetté's, heard Mass at Nulato on 25 March 1906 (the "
     "Annunciation): \"We arrived in time for service, and enjoyed the natives' voices raised in the Latin chants "
     "as well as in hymns wisely put into the vernacular.\"", "Loyens 1966 pp. 113-118, quoting Stuck 1915"),
    ("The midwinter Feast for the Dead came to fall at Christmas and New Year's, which \"greatly facilitated the "
     "work of the Missionaries who quickly seized this opportunity to make Christmas a major event in the year\", "
     "but also brought conflicts over the night-long dancing.", "Loyens 1966 p. 194"),
    ("In 1950 the mission was renamed \"Mission of Our Lady of the Snows.\" \"This liturgical feast is celebrated "
     "on August 5th every year\", at the end of the fishing season, and drew Upper and Lower Koyukon together.",
     "Loyens 1966 pp. 173-175"),
    ("Jetté's Koyukon prayer book, Yoyit Rokanaga. Nulator Roka Do-Daletloye (1904), 126 pages of prayers, "
     "liturgy and hymns, was the only other Catholic work printed in Koyukon.", "KAD Introduction"),
]

# The Episcopal missions upriver (shown with the Episcopal calendar).
CHURCH_HISTORY = [
    ("Under the Comity Plan of the mid-1880s the Episcopal Church was given the valley of the Yukon, where the "
     "Church of England had worked since its mission at Fort Yukon (1847). An Anglican day school opened at "
     "Nuklukayet, near Tanana, in 1883, and the American Episcopal Church took over the Anglican mission at Anvik, "
     "downriver, in 1887.", "Williams 2009 pp. 153, 157-158"),
    ("The Anglican Thomas H. Canham of Canada came to Fort Adams, near Tanana, in 1888 or 1889 and began "
     "translating from the Book of Common Prayer into Upper Koyukon. The Episcopal missionary Jules L. Prevost came "
     "to Fort Adams in 1891.", "KAD Introduction"),
    ("Prevost and Canham printed a 16-page hymn booklet in 1894 on the press at St. James Mission, Fort Adams: "
     "\"the first printing done in the Koyukon language in Alaska\". In 1900 the mission moved twelve miles "
     "upriver; Prevost later printed hymnals at Tanana (1901, 1907) and a Service Book (1908).",
     "KAD Introduction"),
    ("St. John's-in-the-Wilderness at Allakaket (1906) was the first mission in the Koyukuk country.",
     "Williams 2009 p. 159"),
    ("\"Ironically, all the missionary literature was printed either in the Lower dialect (Catholic) or the Upper "
     "(Episcopalian).\"", "KAD Introduction"),
]

# Shown with the Alaska Orthodox calendar.
ORTHODOX_HISTORY = [
    ("Nulato \"was the last trading post to be founded by the Russian-American Company in interior Alaska "
     "(1838)\". Malakhov reached the mouth of the Nulato River on 10 March 1838 and came back in March 1839 to "
     "build the post.", "Loyens 1966 pp. 98-101"),
    ("Russian Orthodox influence came \"through Russian priests and Russian members of the Orthodox Church\": "
     "Koyukon of the Ulukuk area came to St. Michael to be baptized in 1844, and the priest at Russian Mission "
     "reached the upper Innoko. Many Nulato baptismal entries note that the parents had been baptized by the "
     "Russians.", "Loyens 1966 pp. 113-118"),
    ("The Russian Orthodox mission at Ikogmiut (Russian Mission), on the lower Yukon, was founded in 1845; it was "
     "moved to St. Michael in 1884.", "Williams 2009 p. 157"),
    ("In 1893 Fr. Ragaru found the upper Innoko people singing a hymn in Slavonic and kissing an icon of the "
     "Mother of God at their Sunday meeting.", "Loyens 1966 pp. 113-118"),
]
