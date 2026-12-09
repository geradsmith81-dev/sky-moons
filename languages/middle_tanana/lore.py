# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Cultural notes for the pop-ups: sky lore, the Moose Creek Bluff paintings, and church words and history.

Sources: MT lexicon = the Middle Tanana Dene lexicon (Kari, MTlexicon-current-july10.lex; line numbers). MCB =
Gutoski and Smith (eds.) (2026), The Transformers' Rock Art Panels at Moose Creek Bluff (printed page numbers).
Cannon 2021 = Chris M. Cannon, Northern Dene Astronomical and Sky-Related Knowledge: A Comparative
Anthropological Study (PhD dissertation, University of Alaska Fairbanks, 2021; printed page numbers). Cannon reports
mostly on neighboring languages (Lower and Upper Tanana, Tanacross, Ahtna, Gwich'in and others); each note says
whose knowledge it is, and none is presented as Middle Tanana unless the source says so.
Text in double quotes is quoted from the place given; everything else is a short summary in the app's own words.
"""
from __future__ import annotations

SKY = [
    ("tetth zaa' is the moon, literally 'night sun'; saa, zaa' means both sun and month, and the sun is dzęę zaa "
     "'day sun'.", "MT lexicon ll. 17956, 25745, 25747"),
    ("The man in the moon, deneh uyii deedhdaane: \"the man staying in the moon now is shining as he trades places "
     "with his grandfather whom he is following at night\".", "em49, MT lexicon ll. 15244-15248"),
    ("moon k'ude ughaann'ts'ę' ndii tadel k'e nich'nii'ąą \"the moon is just half, it will be red as it sets\".",
     "em49, MT lexicon ll. 9084-9085"),
    ("unaach'edeeniit'eyh \"halo around the moon\"; unaxwch'eneeniit'iyh \"there is a ring around it (the moon)\".",
     "EM49, MT lexicon ll. 19212-19217"),
    ("tetth zaa' nee'eł ch'eniłdzeey' k'ude \"the moon is shining for us now\".", "em49, MT lexicon l. 7480"),
    ("unenh taadeł k'utl'aay na'iide'ąą \"in the coming months it (sun) is returning\".", "EM46, MT lexicon l. 752"),
]

# From Cannon 2021: how the Northern Dene read the moon and sky. Each note names the people it comes from.
MOON_SIGNS = [
    ("Names for the phases of the moon vary widely within and across the Northern Dene languages: \"rather than "
     "using a regular or standardized set of names for the phases of the moon, the Northern Dene system is based "
     "on describing what that moon looks like, where any valid description apparently suffices.\" The phase "
     "phrases in this app are descriptions of that kind, made from Middle Tanana words.", "Cannon 2021 p. 342"),
    ("Upper Tanana elders Roy and Cora David called a waxing moon 'the moon is going to be good' and a waning moon "
     "'the moon is not going to be good': a growing moon becomes fat and gives longer moonlight for checking traps, "
     "hunting and fishing.", "Cannon 2021 p. 340"),
    ("A Tanacross elder, Larry Jonathan, called a crescent moon lying on its back stsaal' 'my belly', a sign of "
     "good luck, like a person leaning back satisfied after a meal.", "Cannon 2021 p. 340"),
    ("Upper Tanana elder Roy Sam learned to count the stars caught inside a ring around the moon: that many days "
     "until the weather changes.", "Cannon 2021 p. 425"),
    ("Lower Tanana elder Robert Charlie: how far away the sundog is tells how long the weather, usually cold, "
     "will last.", "Cannon 2021 p. 425"),
    ("Tanacross, Ahtna and Koyukon people read falling stars as a sign of cold weather coming.",
     "Cannon 2021 pp. 403-404"),
]

# From Cannon 2021: the solstice, the months and the year (for saa tsidl and the 12 and 13 moons page).
SOLSTICE = [
    ("Across the Northern Dene, months were reckoned by the moon, each named for a natural or social event that "
     "came in it.", "Cannon 2021 p. 255"),
    ("At the solstices Tanacross people swapped the moccasin on the left foot with the one on the right, to "
     "prepare for the change of season; the Lower Tanana Dene Dictionary notes \"People switched moccasins at "
     "solstice.\" A Tanacross name for December is 'when he changes his socks'.", "Cannon 2021 pp. 254-255"),
    ("Upper Tanana elder Cora David said people knew the winter solstice, the shortest day, when they saw a "
     "certain star at dawn (Cannon suggests Altair), rather than by the sun.", "Cannon 2021 pp. 257-258"),
    ("Cannon did not learn an explicit Dene method for keeping the moons in step with the solar year, and "
     "suggests that many natural signs were watched to keep them together. The solstice rule in this app is "
     "one such way, not a recorded Middle Tanana rule.", "Cannon 2021 p. 257"),
]

ECLIPSE = [
    ("In the Tanana stories Raven brought the sun and the moon out of Grizzly Man's box and released them into "
     "the sky. In a version by David Paul, Raven's image can be seen in the face of the full moon.", "MCB p. 432"),
    ("The hole in the sky-dome made by the winter animals usually cannot be seen, but it may be perceived during "
     "solar and lunar eclipses.", "MCB p. 342"),
    ("Activities during an eclipse helped the sun and moon return. \"Lunar eclipses were mitigated by communal food "
     "sharing, songs, and dances.\"", "MCB p. 437"),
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


# Church words in Middle Tanana, each checked against the lexicon line given (tools/check_mtlex.py).
CHURCH_WORDS = [
    ("k'ugh xuldhede", "God, lit. 'the one who is in charge' (Episcopal term)", 6750),
    ("yaa kaage xwt'een", "God, lit. 'person of the sky surface'", 11046),
    ("Neexwta'", "Our Father", 17411),
    ("ch'enenhk'a' sudeniiy", "Holy Ghost, lit. 'well-regarded spirit'", 11975),
    ("yaaku", "heaven", 11041),
    ("neejexchii dhe'aan", "cross, crucifix, lit. 'object on the chest'", 608),
    ("gįįhii", "priest, minister", 8324),
    ("tanch'eleeze", "bishop, lit. 'one that baptizes'", 13694),
    ("gįįhii ch'eliige'", "hymn, church song", 8326),
    ("neeghe dedeniiy yex", "church", 15777),
    ("dzęę teedle'aay", "Christmas, lit. 'important day'", 962),
    ("dzeenh teedle'aayi", "Christmas, lit. 'great day'", 7417),
    ("una'ultuni", "the new year, the next period of time", 18224),
    ("'aamiin", "amen", 1045),
    ("dzeenh ts'ę' dzeen nach'its'ekaan", "\"on Saturday we pray\"", 11093),
]

CHURCH_HISTORY = [
    ("The Rev. Charles Rice held the first Episcopal service in Fairbanks, in a saloon, in 1903 (a Catholic mission "
     "had come in 1902). St. Matthew's Mission was founded in 1904 as a church, reading room and hospital; St. "
     "Paul's Chapel was built at Chena in 1910.", "MCB pp. 253-254; Williams 2009 p. 159"),
    ("Archdeacon Hudson Stuck arrived in 1904 and worked with the Native villages along the Tanana; St. Matthew's "
     "Chapel was established at Chena Village, and the rectors of St. Matthew's held services at Chena Village and "
     "Salcha into the 1930s. Neither village recovered from the 1919 influenza.", "MCB p. 254"),
    ("Laura Anderson's According to Mama, quoted throughout the LTDD as LA56, was published by the St. Matthew's "
     "Episcopal Guild.", "MCB references (Anderson 1957)"),
    ("In the winter of 1892-93 the Episcopal missionary Jules Prevost went 370 miles up the Tanana by dog sled from "
     "St. James Mission at Nuklukayet, crossed to Fortymile, and probably preached to the Goodpaster and Big Delta "
     "people on his way back.", "Mishler 1986 pp. 74-76"),
    ("Margaret Wightman \"arrived at Salchaket in 1909 to begin the American Episcopal Church's work\".",
     "Mishler 1986 p. 98"),
    ("In 1912 several Goodpaster and Big Delta men left Salchaket and went upriver to help establish the Episcopal "
     "mission (Betticher 1913).", "Mishler 1986 p. 14"),
]

# The Orthodox Church among the Goodpaster people (shown with the Alaska Orthodox calendar).
ORTHODOX_HISTORY = [
    ("Near the turn of the 20th century cremation was given up at Goodpaster village, and \"Goodpaster village "
     "residents were buried in graves marked with Russian Orthodox crosses.\" No Orthodox priest is known to have "
     "visited; the custom probably came through the Ahtna chief Nicolai, an apostle of the Orthodox Church, since "
     "Abraham Luke's father, his uncle Chief Jarvis and his grandmother were half Ahtna and spoke some Russian.",
     "Mishler 1986 pp. 36-37"),
    ("After the first Episcopal missionaries came (Jules Prevost in 1892, and others after 1900), the Orthodox "
     "crosses and white canvas roofs on the graves were replaced with white picket fences.", "Mishler 1986 p. 38"),
]
