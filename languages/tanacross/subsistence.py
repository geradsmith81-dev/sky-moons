# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Subsistence through the moons of the Tanacross year: hunting, fishing, trapping, gathering plants, wood and bark,
processing, storage.

Each note gives what the source says and where. Text in double quotes is quoted exactly (checked by
tools/check_tcwords.py against text copies of the sources); everything else is a short summary in the app's own
words. Sources:
  * Haynes and Simeone 2007: Terry L. Haynes and William E. Simeone, Upper Tanana Ethnographic Overview and
    Assessment, Wrangell-St. Elias National Park and Preserve (ADF&G Division of Subsistence Technical Paper 325).
    The seasonal round of the Mansfield and Ketchumstuk bands, the ancestors of the Tanacross and Dot Lake people,
    is on pp. 28-34; Tanacross in the 1970s on pp. 122-124. Printed page numbers.
  * Simeone 1990: William E. Simeone, Identity, History and the Northern Athabaskan Potlatch (PhD thesis, McMaster
    University), from fieldwork in Tanacross in the 1970s and 1987. The village year is on pp. 33-39. Printed page numbers.
  * Simeone 1998: William E. Simeone, The Northern Athabaskan Potlatch in East-Central Alaska, 1900-1930, Arctic
    Anthropology 35(2):113-125. The copy used is a scanned image read by OCR; quotations were checked against it.
  * Smith 2020: Gerad M. Smith, Ethnoarchaeology of the Middle Tanana Valley, Alaska (PhD
    dissertation, UAF, 2020), the Tanana seasonal round on pp. 70-72. It describes the Middle Tanana round; notes
    from it say so.
Notes are placed in the moon whose Gregorian month the source names (tc_words.MOONS gives each moon's month).
Where a source names only a season, the app places the note in a moon of that season. The thirteenth moon has
the notes the sources give for early fall; that placement is the app's.
"""
from __future__ import annotations

# The yearly round, in general (shown on the Subsistence page and in the seasonal-round pop-up).
ROUND = [
    ("The Tanacross people, and their neighbors at Dot Lake, \"are descendants of the Mansfield and Ketchumstuk "
     "bands and speak the Tanacross language.\"", "Simeone 1998 p. 115"),
    ("At contact the Mansfield and Ketchumstuk bands used the country from the Middle Fork of the Fortymile River "
     "south to the Tanana River, and from the Mosquito Flats east to the Ladue River. A Tanacross elder said: "
     "\"These people [Ketchumstuk] and Mansfield were all like one people. Just all one tribe\".",
     "Haynes and Simeone 2007 p. 28"),
    ("The bands kept semi-permanent villages at Lake Mansfield and Ketchumstuk but spent much of the year at "
     "camps in the outlying country. Dihthâad, 'deep creek', on Fish Creek half a mile below Mansfield village, was "
     "lived at for hundreds of years (Shinkwin 1979).", "Haynes and Simeone 2007 p. 28"),
    ("\"Keenly attuned to their environment, small family groups closely monitored weather patterns and animal "
     "movements to plan and conduct their harvest activities.\"", "Haynes and Simeone 2007 p. 21"),
    ("Whitefish, caribou and moose were the foundations of the diet; caribou numbers rose and fell a great deal, "
     "and when they were low people relied on other, more evenly spaced resources.",
     "Haynes and Simeone 2007 pp. 23, 31"),
    ("Of the Middle Tanana, downriver: \"The year was divided into twelve months of differing length periods of "
     "resource availability, rather than solar or fixed lunar periods\"; McKennan, among the Upper Tanana, was "
     "given thirteen moons.", "Smith 2020 p. 71"),
    ("\"Salmon runs were negligible farther up the Tanana above the Volkmar River, and groups upriver oriented "
     "their whitefish harvests differently.\" Tanacross country is above the Volkmar.", "Smith 2020 p. 71"),
]

# Notes by Gregorian month (1 = January). Each entry: (activity, text, source).
BY_MONTH = {
    8: [
        ("hunting", "In the 1980s: \"Fall is the most intense time of year for hunting. During the last two weeks "
         "of August moose and caribou season opens and lasts from two to three weeks.\"", "Simeone 1990 p. 33"),
        ("hunting", "Ahtna men from Mentasta sometimes joined the Mansfield-Ketchumstuk band for moose hunting in "
         "late summer north of the Tanana, usually hunting partners or kin.", "Haynes and Simeone 2007 p. 29"),
        ("hunting", "Dall sheep were hunted in late summer and early fall, at the head of the Robertson River or as "
         "far south as the Mentasta Mountains: a hunter behind a rock blind called the sheep, or men drove them "
         "into snares at the heads of draws.", "Haynes and Simeone 2007 p. 32"),
        ("gathering", "\"Blueberries, as well as low bush and high bush cranberries, are plentiful in the late "
         "summer and early fall.\"", "Simeone 1990 p. 26"),
        ('gathering', 'A Dot Lake woman remembered the old trading trips to the Tanana: people would "come back when berries ready to ripe, August or September."',
         'Simeone 1990 p. 93'),
        ('gathering', 'Among the upper Tanana bands: "Women collected a variety of edible roots, plants, and berries until the first frost." Wild rhubarb, Labrador tea, raspberries, blueberries and cranberries were put up for the winter, and birch bark and spruce roots were gathered for baskets.',
         'Haynes and Simeone 2007 p. 37'),
    ],
    9: [
        ("hunting", "Of the Tanana Valley: \"In September, bands moved to the caribou fences for upkeep and "
         "maintenance in anticipation of the migrations.\"", "Smith 2020 p. 72"),
        ("hunting", "The largest fence of the Mansfield-Ketchumstuk band was about 20 miles long and \"extended from "
         "a few miles beyond Lake Mansfield on down the Mosquito Fork nearly to Ketchumstuk\" (McKennan 1981).",
         "Haynes and Simeone 2007 p. 30"),
        ("hunting", "People from as far as Dawson came to Ketchumstuk to hunt at the fence in the fall and late "
         "spring migrations, and Upper Ahtna from Mentasta walked more than 200 miles there and back for dried "
         "caribou meat.", "Haynes and Simeone 2007 p. 30"),
        ("storage", "Caribou \"were taken in such quantity that the band was able to subsist largely on the dried "
         "meat throughout the winter\" (McKennan 1981), though the authors note that food shortages were common.",
         "Haynes and Simeone 2007 p. 31"),
        ("hunting", "After the repeating rifle came in, \"the autumn caribou hunts continued to be communal "
         "activities managed by the old leading men who told people when to hunt and what animals to kill.\"",
         "Simeone 1990 p. 66"),
        ('storage', '"Berries were preserved in bear grease and the fat was used as tallow to make candles."',
         'Haynes and Simeone 2007 p. 33'),
        ('materials', 'Of the Tanana Valley: spears were made in summer, "while bows and arrows tended to be crafted in the fall."',
         'Smith 2020 p. 78'),
    ],
    10: [
        ("processing", "Oscar Isaac of Tanacross: after a moose was killed its ears and head skin were placed high "
         "in a tree, to give thanks to its spirit and for future luck in hunting.", "Haynes and Simeone 2007 p. 31"),
        ("processing", "\"If warm weather prevailed in the early fall, the meat was cut into thin strips and dried "
         "for later consumption. More typically, meat was frozen and stored in high caches.\"",
         "Haynes and Simeone 2007 p. 32"),
        ("hunting", "Fall moose hunting was done alone or together: several men set snares along a brush fence at "
         "the foot of a hill and drove the moose over it by shouting or with fire.", "Haynes and Simeone 2007 p. 32"),
        ("hunting", "In the 1970s almost everyone hunted moose upriver and caribou along the Taylor Highway in the "
         "state season, competing with hunters from Fairbanks and the military bases.",
         "Haynes and Simeone 2007 p. 123"),
        ("feasting", "In 1924 the missionary Arthur Wright had the village council forbid potlatch invitations from "
         "October 1 to June 1, \"the eight busy months of the year\"; people kept the rule only until he left.",
         "Simeone 1990 p. 58; Simeone 1998 p. 123"),
        ('storage', '"The harvested fish were frozen, placed in birch bark baskets and stored in outdoor caches for later consumption and to feed dogs."',
         'Haynes and Simeone 2007 p. 38'),
        ('materials', 'Among the upper Tanana: "Hunters periodically burned hillsides and areas near a good water source at the base of small hills, to promote regeneration of the area with willows and grasses favored by moose."',
         'Haynes and Simeone 2007 p. 37'),
        ('materials', 'Roy Mitchell (Johnson 1981) learned from Tanacross elders that burning was done to lower the fire danger to villages and to help moose, furbearers and edible plants; the practice was stopped after the Alaska Highway was built.',
         'Smith 2020 p. 78'),
    ],
    11: [
        ("travel", "\"At the first snowfall and until the following spring, the regional band typically divided "
         "into smaller local bands and moved to semi-permanent camps where fish and meat had been cached for "
         "consumption during the winter months.\"", "Haynes and Simeone 2007 p. 33"),
        ("trapping", "\"Lynx were targeted in early winter for their meat, oil, and fur.\"",
         "Haynes and Simeone 2007 p. 34"),
        ("trapping", "In 1987 five men trapped at Tanacross, two of them steadily, checking traps every two or three "
         "days by snow machine; marten and lynx were the best furs.", "Simeone 1990 p. 35"),
        ("hunting", "A hunter who found an occupied bear den prodded the bear with a spear or long pole, or smoked "
         "it out, and speared it as it came out.", "Haynes and Simeone 2007 p. 34"),
        ("feasting", "In the dark months the village gathers at Thanksgiving for a big feast, to which people from "
         "other villages are invited.", "Simeone 1990 p. 36"),
        ('materials', 'When a leader decided to stay in a place for the winter, "he directed his people to make a bark house", a large semi-subterranean house for a big household.',
         'Simeone 1990 p. 119'),
        ('processing', 'Moose hooves and legs "were boiled in a large birch bark basket"; "Indian ice cream" was dried, pounded tenderloin whipped with moose grease in a birch bark container.',
         'Haynes and Simeone 2007 p. 32'),
    ],
    12: [
        ("feasting", "\"On Christmas Eve there is often a school play in the community hall, a midnight Church "
         "service, and a stroll around the village, during which participants stop at each house and sing "
         "Christmas carols in the Tanacross language and in English.\"", "Simeone 1990 p. 36"),
        ("feasting", "The old winter ceremony of gift exchange \"has been replaced by a Christmas festival which "
         "includes an exchange of gifts\", among all the village, names drawn from a hat.", "Simeone 1990 p. 162"),
        ("storage", "A woman from the Goodpaster River told how fish buried in a bark-lined pit in summer were dug "
         "up for a feast about Christmas time; Haynes and Simeone think the Mansfield and Ketchumstuk bands "
         "probably did the same (Anderson 1956).", "Haynes and Simeone 2007 p. 28"),
        ("feasting", "Of the Tanana Valley: \"Groups coalesced again near the winter solstice for a lengthy period "
         "of festivities and feasting.\"", "Smith 2020 p. 71"),
    ],
    1: [
        ("travel", "\"The first months of the new year are usually the coldest, the temperature sometimes hovering "
         "around -60 F. for weeks at a time.\" From January until late March village life is quiet.",
         "Simeone 1990 p. 37"),
        ("feasting", "Of the Middle Tanana: January was spent in the villages on stored food, and only then were "
         "the long cycles of Raven and of the Traveler told.", "Smith 2020 p. 71"),
        ("hunting", "In winter a shaman might be asked who would have luck: covered in a mound of snow, he shook "
         "one of the willow spears the hunters threw into it (a Tanacross elder, in Vitt 1971).",
         "Haynes and Simeone 2007 pp. 33-34"),
        ("processing", "Firewood is the most constant winter concern, cut from white spruce near the river or "
         "bought.", "Simeone 1990 p. 36"),
    ],
    2: [
        ("hunting", "\"Men on snowshoes tracked caribou and moose when conditions permitted and shot them with bow "
         "and arrow.\"", "Haynes and Simeone 2007 p. 33"),
        ("trapping", "Small game was taken all year but often in winter: snowshoe hares chased down or called, "
         "porcupines treed by dogs, muskrats speared or netted at a hole cut in their push-up.",
         "Haynes and Simeone 2007 p. 34"),
        ("hunting", "In the 1970s young men hunted in winter, by snow machine in the country north of the village, "
         "and many women kept rabbit snare lines.", "Haynes and Simeone 2007 p. 123"),
        ('storage', 'In a mid-19th century famine the Tetlin people "reportedly survived by eating muskrats and roots stored in muskrat caches."',
         'Haynes and Simeone 2007 p. 25'),
    ],
    3: [
        ("hunting", "Of the Tanana Valley: \"March was the most critical period of potential annual starvation\"; "
         "\"Crusted snow allowed hunters and dogs to take moose who broke through the snow and could not move "
         "quickly.\"", "Smith 2020 p. 71"),
        ("trapping", "\"Furs caught during the winter were traded in March, payment being made in goods, not cash "
         "(McKennan 1959: 26).\"", "Simeone 1990 p. 63"),
        ("feasting", "In the last week of March the village hosts the Tanacross dog race, with a banquet and a "
         "drawing for positions the evening before.", "Simeone 1990 p. 37"),
        ('materials', 'Of the Tanana Valley: red ochre "must be purchased from the earth by leaving behind gifts when it was taken, similar to leaving gifts for mice and squirrels if their cache contents were used for food."',
         'Smith 2020 p. 69'),
    ],
    4: [
        ("travel", "\"By mid April the days are noticeably longer and much warmer.\" The village waits for breakup.",
         "Simeone 1990 p. 38"),
        ("trapping", "In the fur-trade years men trapped lynx, marten, fox and beaver in winter, and \"In the spring "
         "both men and women trapped and hunted muskrats.\"", "Simeone 1990 p. 62"),
        ("hunting", "In the 1970s young men hunted waterfowl in the spring and trapped beaver.",
         "Haynes and Simeone 2007 p. 123"),
        ('materials', 'Bark came off the trees in spring: "Bark canoes were constructed in the spring, when the bark was easily removed from the trees (McKennan 1981:537)." Men built the frame of birch or spruce; women fitted the bark, sewed the seams with spruce root and sealed them with spruce pitch.',
         'Haynes and Simeone 2007 p. 19'),
        ('materials', "Of the Upper Tanana: the headman's semi-subterranean house was roofed with spruce bark, and spruce bark could only be taken off in sheets in the spring.",
         'Smith 2020 pp. 64-65'),
        ('materials', 'Of the Middle Tanana: "As plants came back to life, the new growth was used for fish trap maintenance."',
         'Smith 2020 p. 71'),
    ],
    5: [
        ("fishing", "\"Fishing at Mansfield Lake and Fish Creek for whitefish, northern pike, and grayling began in "
         "the late spring and continued until mid-July and was a major harvest activity\".",
         "Haynes and Simeone 2007 p. 28"),
        ("hunting", "Caribou were taken at the fences in the late spring migration as well as the fall; in May 1937 "
         "Froehlich Rainey met \"Mentasta Johny [sic] and friend near Fish Creek where they had shot 7 caribou\".",
         "Haynes and Simeone 2007 pp. 30-31"),
        ("gathering", "Women set snares over the nests of ducks and geese, and women and children caught the birds "
         "and gathered eggs; brooding females with ducklings were left alone.", "Haynes and Simeone 2007 p. 30"),
        ("travel", "In late May and early June the fire-fighting season begins, the main paid work for the men.",
         "Simeone 1990 p. 38"),
        ('materials', 'In spring, when the leaves came out, people took birch bark and sewed it into new tents (McKennan 1959).',
         'Haynes and Simeone 2007 p. 23'),
    ],
    6: [
        ("hunting", "\"Early in the summer, several young men were directed to climb a hill east of Mansfield Lake "
         "and watch for caribou migrating from the north.\" A signal fire called the fish camp to the hunt.",
         "Haynes and Simeone 2007 p. 29"),
        ("fishing", "Summer fishing runs from June to August with the weir and dip net. \"Whitefish is the favored "
         "species.\" They are caught in Mansfield Creek, split and air dried.", "Simeone 1990 p. 38"),
        ("feasting", "\"During the summer, memorial potlatches took place out of doors and within enclosures "
         "constructed of poles. In the winter potlatches were held in large dwellings\".", "Simeone 1998 p. 117"),
        ("gathering", "From late spring into early fall people gathered berries, roots and plants, and birch bark "
         "and spruce roots for baskets, cooking vessels, cradleboards and canoes.", "Haynes and Simeone 2007 p. 30"),
        ('gathering', "Birch sap, k'įįł, is a summer harvest: the Tanacross Learners' Dictionary's example sentence for it is 'they only collect birch sap during the summer'.",
         "TLD 'sap (birch)', printout p. 122"),
        ('materials', '"Birch bark and spruce roots were needed to make baskets, cooking vessels, tools, cradleboards, and canoes."',
         'Haynes and Simeone 2007 p. 30'),
        ('materials', 'Of the Tanana Valley: "Green (fresh with sap running) spruce logs (2-inch diameter) were desired for bear spears"; "Spears were a summer crafting item".',
         'Smith 2020 p. 78'),
    ],
    7: [
        ("hunting", "\"Another caribou hunt occurred in mid-summer, when caribou calves were targeted in the area "
         "south of Mansfield Lake.\" Women preferred the dark fur and light skins of young caribou for clothing.",
         "Haynes and Simeone 2007 p. 29"),
        ("fishing", "\"In late June and July, Tanacross people go to the Ahtna villages of Gulkana and Copper "
         "Center, and rent fish wheels\" from friends and relatives, for Copper River salmon.", "Simeone 1990 p. 39"),
        ("hunting", "In summer moose fed on young willow and grew fat; a lone hunter set babiche snares on a moose "
         "trail, or dogs drove moose into a snare fence.", "Haynes and Simeone 2007 p. 29"),
        ("feasting", "After potlatch invitations were forbidden from October to June in 1924, the missionary "
         "admitted \"though the Indians did have potlatches in June and July\".", "Simeone 1990 p. 58"),
        ('gathering', 'Of the Middle Tanana: "Late summer was devoted to the preparation of the fish and gathering fruit, vegetable, and rootstock."',
         'Smith 2020 p. 71'),
        ('processing', 'Fresh and dried fish "were cooked in boiling water, produced by placing heated stones into a birch bark basket."',
         'Haynes and Simeone 2007 p. 28'),
    ],
}

# The thirteenth moon, when there is one, comes at the end of the year (early fall).
LEAP = [
    ("gathering", "Berries were picked into the early fall: blueberries and low and high bush cranberries.",
     "Simeone 1990 p. 26; Haynes and Simeone 2007 p. 30"),
    ("gathering", "\"Women collected a variety of edible roots, plants, and berries until the first frost.\"",
     "Haynes and Simeone 2007 p. 37"),
    ("hunting", "Sheep hunting in the mountains ran from late summer into early fall.",
     "Haynes and Simeone 2007 p. 32"),
]

ACTIVITY_LABEL = {"hunting": "Hunting", "fishing": "Fishing", "trapping": "Trapping", "gathering": "Gathering",
                  "processing": "Preparing food", "storage": "Storing food", "travel": "Moving camp",
                  "feasting": "Feasts, potlatches and gatherings",
                  "materials": "Wood, bark and other materials"}


def for_moon(key: str) -> list:
    from . import words as tw
    if key == "leap":
        return LEAP
    m = tw.BY_KEY.get(key)
    return BY_MONTH.get(m["month"], []) if m else []


def by_moon() -> dict:
    """Notes for every moon key (the shape the pages and tests use)."""
    from . import words as tw
    return {k: for_moon(k) for k in tw.LEAP_ORDER}
