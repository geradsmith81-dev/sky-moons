# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Cultural notes for the pop-ups: sky lore, the Moose Creek Bluff paintings, and church history.

Sources: McRoy 1973 = McRoy, Beginning Tanacross Dictionary (typescript, 1973; printed pages). MCB = Gutoski and
Smith (eds.) (2026), The Transformers' Rock Art Panels at Moose Creek Bluff (printed page numbers). Cannon 2021 =
Chris M. Cannon, Northern Dene Astronomical and Sky-Related Knowledge: A Comparative Anthropological Study (PhD
dissertation, University of Alaska Fairbanks, 2021; printed page numbers). Cannon reports on Tanacross and on
neighboring languages (Lower and Upper Tanana, Ahtna, Gwich'in and others); each note says whose knowledge it is.
Simeone 1990, Simeone 1998, Haynes and Simeone 2007 and Smith 2020 are described in subsistence.py.
Text in double quotes is quoted from the place given; everything else is a short summary in the app's own words.
"""
from __future__ import annotations

SKY = [
    ("gheldzeey is the moon and saa both the sun and the month; sén' is a star. Month names are 'X s̲ăa'' with "
     "the possessed form s̲ăa' (Ch'es̲h̲ăan' S̲ăa' 'eagle month'), or begin with wunenh 'month of'.",
     "TLD 'moon', 'sun', 'month', 'star', 'March'"),
    ("The winter solstice is saa dzé'edeex de' 'when the sun divides', and an eclipse of the sun tadasaaghin'ąą, "
     "'the sun came up the wrong way'. The Big Dipper, k'eltah, was used to tell time.",
     "TLD 'solstice (winter)', 'eclipse (solar)', 'Big Dipper'"),
    ("McRoy's word for hail, taatsąą' ch'inłut, begins with taatsąą' 'raven'; łut is 'ice'. The Learners' "
     "Dictionary has ch'inł̲uut 'hail', also 'unripe blueberries'.", "McRoy 1973 pp. 3, 6; TLD 'hail'"),
    ("A Tanacross elder, Larry Jonathan, called a crescent moon lying on its back stsaal' 'my belly' (McRoy too "
     "has stsaal' 'my belly'), a sign of good luck, like a person leaning back satisfied after a meal.",
     "Cannon 2021 p. 340; McRoy 1973 p. 8"),
]

# From Cannon 2021: how the Northern Dene read the moon and sky. Each note names the people it comes from.
MOON_SIGNS = [
    ("Names for the phases of the moon vary widely within and across the Northern Dene languages: \"rather than "
     "using a regular or standardized set of names for the phases of the moon, the Northern Dene system is based "
     "on describing what that moon looks like, where any valid description apparently suffices.\" The Tanacross Learners' Dictionary gives three: waxing, full and waning moon.", "Cannon 2021 p. 342; TLD 'moon'"),
    ("Upper Tanana elders Roy and Cora David called a waxing moon 'the moon is going to be good' and a waning moon "
     "'the moon is not going to be good': a growing moon becomes fat and gives longer moonlight for checking traps, "
     "hunting and fishing.", "Cannon 2021 p. 340"),
    ("Upper Tanana elder Roy Sam learned to count the stars caught inside a ring around the moon: that many days "
     "until the weather changes.", "Cannon 2021 p. 425"),
    ("Lower Tanana elder Robert Charlie: how far away the sundog is tells how long the weather, usually cold, "
     "will last.", "Cannon 2021 p. 425"),
    ("Tanacross, Ahtna and Koyukon people read falling stars as a sign of cold weather coming.",
     "Cannon 2021 pp. 403-404"),
]

# From Cannon 2021: the solstice, the months and the year (for the December moon and the 12 and 13 moons page).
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
     "one such way, not a recorded Tanacross rule.", "Cannon 2021 p. 257"),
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


CHURCH_HISTORY = [
    ("The Episcopal mission at Tanana Crossing was begun at the request of Chief Isaac, a headman of the "
     "Mansfield-Ketchumstuk people, according to the Rev. E. L. McIntosh; the Church bought the buildings of the "
     "abandoned government telegraph station there.", "Simeone 1990 p. 57"),
    ("The first missionary, Margaret Graves, wrote from Tanana Crossing in the winter of 1912 that \"[m]ost of the "
     "Indians are industrious\", and wished they would give up the potlatch.", "Simeone 1990 pp. 57-58"),
    ("In 1917 McIntosh, the third missionary at Tanacross, reluctantly agreed \"not to interfere with their old "
     "customs\", because the people had asked him not to.", "Simeone 1990 p. 58"),
    ("In 1924 Arthur Wright, \"a half Athabaskan missionary\", had the village council forbid potlatch invitations "
     "from October 1 to June 1; the people went back to their potlatches when he left, and Wright later came to "
     "see the potlatch as an important ceremony.", "Simeone 1990 p. 58; Simeone 1998 p. 123"),
    ("On Christmas Eve carols are sung from house to house \"in the Tanacross language and in English\".",
     "Simeone 1990 p. 36"),
]

# Shown with the Alaska Orthodox calendar.
ORTHODOX_HISTORY = [
    ("The Tanacross people are related by blood and marriage to the Ahtna of Mentasta, Chistochina and Gulkana, "
     "and to the Upper Tanana people of Northway and Tetlin.", "Simeone 1998 p. 115"),
    ("The upper Tanana was far from the Russian posts: Tanacross and Upper Tanana have only four Russian loan "
     "words, against 21 in Upper Ahtna and 62 in Western Ahtna.", "Simeone 1990 p. 48"),
]
