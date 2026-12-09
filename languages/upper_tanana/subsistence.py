# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Subsistence through the moons of the Upper Tanana year: hunting, fishing, trapping, gathering, processing, storage.

Each moon lists, first, the Upper Tanana harvest sentences of the Tetlin Dictionary (Milanowski 2007), quoted
exactly with their English and page; then the Upper Tanana notes of Robert McKennan, from The Upper Tanana Indians
(McKennan 1959) and his 1929-30 field journals (Mishler and Simeone 2006); then notes on the neighboring Tanacross people (the Mansfield-Ketchumstuk
band, from Haynes and Simeone 2007 and Simeone 1990 and 1998) and the Tanana downriver (Smith 2020), each saying
whose round it describes. The dictionary's sentences do not name a month: the app places each in the moon whose
work it describes, and that placement is the app's.

Text in double quotes is quoted exactly (the English sources are checked by tools/check_utwords.py against text
copies of them); everything else is a short summary in the app's own words. Sources:
  * TD: Paul Milanowski, Nee'aaneegn' Tetlin Dictionary (2007), cited by section and printed page (see ut_words.py).
  * Haynes and Simeone 2007: Terry L. Haynes and William E. Simeone, Upper Tanana Ethnographic Overview and
    Assessment, Wrangell-St. Elias National Park and Preserve (ADF&G Division of Subsistence Technical Paper 325).
    The seasonal round of the Mansfield and Ketchumstuk bands, the ancestors of the Tanacross and Dot Lake people,
    is on pp. 28-34; Tanacross in the 1970s on pp. 122-124. Printed page numbers.
  * Simeone 1990: William E. Simeone, Identity, History and the Northern Athabaskan Potlatch (PhD thesis, McMaster
    University), from fieldwork in Tanacross in the 1970s and 1987. The village year is on pp. 33-39.
  * Simeone 1998: William E. Simeone, The Northern Athabaskan Potlatch in East-Central Alaska, 1900-1930, Arctic
    Anthropology 35(2):113-125.
  * Smith 2020: Gerad M. Smith, Ethnoarchaeology of the Middle Tanana Valley, Alaska (PhD dissertation, UAF, 2020),
    the Tanana seasonal round on pp. 70-72. It describes the Middle Tanana round; notes from it say so.
Notes are placed in the moon whose Gregorian month the source names (ut_words.MOONS gives each moon's month).
Where a source names only a season, the app places the note in a moon of that season. The thirteenth moon has
the notes the sources give for early fall; that placement is the app's.
"""
from __future__ import annotations

# The yearly round, in general (shown on the Subsistence page and in the seasonal-round pop-up).
ROUND = [
    ("\"The natives recognize thirteen lunar months, their year beginning in October with the rutting season of "
     "the moose.\"", "McKennan 1959 p. 111"),
    ("\"The nomadic life of the natives is governed by the food quest, and consequently their migrations follow an "
     "annual cycle\", which Chief Sam, born at Last Tetlin, described to McKennan.", "McKennan 1959 p. 46"),
    ("\"The major food animals are the caribou, moose, and sheep, and of these the caribou is by far the most "
     "important.\"", "McKennan 1959 p. 32"),
    ("Upper Tanana fishing \"is largely confined to the single month of July\".", "McKennan 1959 p. 36"),
    ("\"Keenly attuned to their environment, small family groups closely monitored weather patterns and animal "
     "movements to plan and conduct their harvest activities.\"", "Haynes and Simeone 2007 p. 21"),
    ("Whitefish, caribou and moose were the foundations of the diet; caribou numbers rose and fell a great deal, "
     "and when they were low people relied on other, more evenly spaced resources.",
     "Haynes and Simeone 2007 pp. 23, 31"),
    ("Of the Middle Tanana, downriver: \"The year was divided into twelve months of differing length periods of "
     "resource availability, rather than solar or fixed lunar periods\"; McKennan, among the Upper Tanana, was "
     "given thirteen moons.", "Smith 2020 p. 71"),
    ("\"Salmon runs were negligible farther up the Tanana above the Volkmar River, and groups upriver oriented "
     "their whitefish harvests differently.\" Tetlin and Northway are far above the Volkmar.", "Smith 2020 p. 71"),
    ("The Tanacross people, next door, \"are descendants of the Mansfield and Ketchumstuk bands and speak the "
     "Tanacross language.\" Their notes follow McKennan's in each moon, labelled.",
     "Simeone 1998 p. 115"),
]

# Upper Tanana sentences from the Tetlin Dictionary, by Gregorian month. Each entry: (activity, text, source).
# The sentence and its English are the dictionary's; the month is the app's placement.
TETLIN = {
    10: [("hunting", "Udzih kaah na'elsee. \"He hunts for caribou.\"", "TD V p. 8"),
         ("hunting", "Udzih kaah uuneh'įh. \"He is looking for caribou.\"", "TD V p. 10")],
    11: [("trapping", "Tthiikaan xaah eeł nįnii'ąą. \"He is setting a trap wolf.\"", "TD V p. 16")],
    12: [("feasting", "ch'ǫǫ, the old-time Christmas hook: \"for receiving a gift when suspended in a doorway on "
          "the end of a stick\".", "TD NV p. 10"),
         ("feasting", "dziin shiit choh: \"holiday, day of special significance\".", "TD NV p. 9")],
    1: [("processing", "Tsat hatnelee. \"He is stacking wood.\"", "TD V p. 12")],
    2: [("trapping", "Gah hadach'eetł'ǫǫ. \"She set snares for rabbits.\"", "TD NV p. 16")],
    3: [("fishing", "Manh k'et tanh nuu' łuugn deh'įh. \"He's fishing through the ice on the lake.\"",
         "TD V p. 6")],
    4: [("storage", "dzanh tsaa': \"muskrat candy (cache)\".", "TD NV p. 13"),
        ("travel", "tanh tet-hook: \"ice which is ready to move down-river (during spring break-up)\".",
         "TD NV p. 10")],
    5: [("travel", "Saa niit'ay eh tuutneehąą. \"With the strong sun the water (creek) is starting to rise\".",
         "TD V p. 22"),
        ("travel", "tanh teedeek: \"spring break-up (ice moving out)\".", "TD NV p. 13")],
    6: [("fishing", "Łuugn kaah tehbiił tii'ehniik. \"The net is set for fish.\"", "TD V p. 6")],
    7: [("fishing", "Łuugn kaah ü'eh nach'ehłoh. \"He is fishing with hook and line.\"", "TD V p. 6"),
        ("processing", "Ba' ehgąyh. \"She is drying fish.\"", "TD V p. 5")],
    8: [("gathering", "Xat ts'exeh ntł'at nehtsayh. \"That woman is picking berries.\"", "TD V p. 12"),
        ("gathering", "Jign naa'ay shiit tł'aaneekąą. \"Blueberries are(setting) in the bucket.\"",
         "TD NV p. 3")],
    9: [("gathering", "Ts'exee iin k'įį daahehłee łehchinh nihdelshyeek. \"The women are gathering together "
         "(collecting) the birch bark (which they took down).\"", "TD V p. 7")],
}
TETLIN_LEAP = [("gathering", "na'įįdeek: \"fall (leaves)\", the leaves fall.", "TD V p. 6")]


# Upper Tanana notes from McKennan: The Upper Tanana Indians (McKennan 1959) and his 1929-30 field journals
# (Mishler and Simeone 2006), by Gregorian month. Journal notes name the place and date of the entry. They come
# before the neighboring peoples' notes (below), which follow, labelled.
M59 = "McKennan 1959"
J06 = "Mishler and Simeone 2006"
UPPER = {
    10: [
        ("hunting", "Chief Sam's round: \"After the moose season the people went up to the head of the Nabesna to "
         "secure sheepskins for winter. Then they would return to the village; make their clothes\".",
         f"{M59} p. 46"),
        ("hunting", "Chisana, 14 October 1929: \"Indian Joe arrived this afternoon from a four-day hunt with a load "
         "of sheep meat. He killed six sheep and two bear so now the camp has plenty of meat.\"", f"{J06} p. 32"),
        ("fishing", "\"A few fish are taken also in the late fall and frozen. These are used largely for dog food "
         "during the winter.\"", f"{M59} p. 35"),
    ],
    11: [
        ("hunting", "The caribou pass through twice a year: \"The winter drive comes through about the end of "
         "November and lasts for several weeks\".", f"{M59} p. 32"),
        ("hunting", "\"By far the most effective method of taking the caribou was with the fence, usually in "
         "conjunction with snares.\" Men and women together drove the animals between two converging lines of "
         "felled timber.", f"{M59} p. 48"),
        ("storage", "\"In the winter, storage of the meat is simple enough for it soon freezes solid.\" The frozen "
         "caribou are stored on platforms or under heavy logs.", f"{M59} p. 32"),
        ("hunting", "Upper Chisana, 28 November 1929: \"They are living almost entirely on caribou killed earlier "
         "in the fall.\"", f"{J06} p. 54"),
    ],
    12: [
        ("hunting", "\"During late November and December, while I was camped at the head of the Nabesna River, some "
         "sixty or seventy thousand caribou crossed the river\".", f"{M59} p. 47"),
        ("hunting", "Upper Chisana, December 1929: \"Titus having killed fourteen on the bar the day before, there "
         "is caribou galore in this camp at present.\"", f"{J06} p. 65"),
        ("processing", "Upper Chisana, 9 December 1929: Corinne fleshed the caribou skin to be cut into babiche for "
         "the filling of McKennan's new snowshoes, while Titus made the bows.", f"{J06} p. 59"),
        ("gathering", "In winter highbush cranberries are gathered and eaten mixed with fat.", f"{M59} p. 37"),
        ("feasting", "In December, with \"the platform caches were literally groaning under their loads of meat, "
         "the Indians yearned for sheep ribs or some equally absent fare, and the killing of a porcupine was cause "
         "for rejoicing.\"", f"{M59} p. 37"),
    ],
    1: [
        ("trapping", "Upper Chisana, 14 January 1930: with the trading posts closed, the Nabesna people were likely "
         "\"scattered in small camps through the trapping country.\"", f"{J06} p. 77"),
        ("feasting", "January 1930: people from Tetlin and the mouth of the Nabesna were invited, with the Copper "
         "River people and those of the Crossing, to Sanford Charley's potlatch at Batzulnetas on the Copper "
         "River.", f"{J06} p. 77"),
        ("trapping", "Hares were snared in drives: the women stood at a row of snares across a brush patch while "
         "the men drove the hares toward them. The hare, abundant in some years, \"is probably the most important "
         "of the smaller animals\".", f"{M59} pp. 34, 60-61"),
    ],
    2: [
        ("fishing", "Nabesna, 5 February 1930: \"There was no caribou run here this year and the Indians have no "
         "meat. Instead they are living on fish, both dried and frozen, which they put up in the summer and the "
         "fall.\"", f"{J06} p. 91"),
        ("trapping", "Nabesna, February 1930: Walter Northway's family left for their trapping camp, the children "
         "in caribou parkas whose hoods were made from the caribou's head skin, with eyes beaded on.",
         f"{J06} pp. 92, 161"),
        ("hunting", "Moose hunting matters most \"in the late winter and early spring when the winter store of "
         "caribou has been consumed and before it is possible to hunt muskrat and ducks\"; the moose are thin, so "
         "caribou back fat saved from the fall enriches the broth.", f"{M59} p. 34"),
    ],
    3: [
        ("fishing", "Tetlin, 2 March 1930: at a lake kept open by warm springs \"The Indians were flipping them "
         "out by the hundreds by means of a small wire hook attached to a small stick\": small pike, boiled for "
         "dog feed.", f"{J06} p. 99"),
        ("hunting", "Tetlin, 11 March 1930: \"Big John was in early with the report that he had killed two moose "
         "about nine miles from camp early yesterday.\"", f"{J06} p. 101"),
        ("hunting", "Muskrats \"are eaten in the early spring before the mating season, after which time their "
         "flesh takes on a heavy, musky flavor.\" Tetlin, 26 March 1930: \"The Indians are very fond of muskrat "
         "flesh.\"", f"{M59} p. 34; {J06} p. 108"),
    ],
    4: [
        ("gathering", "\"For a few weeks in the early spring the natives gather the root of a leguminous plant, "
         "probably Hedysarum mackenzii.\" It is eaten fresh or boiled, and a little is stored underground in "
         "brush-lined caches.", f"{M59} p. 36"),
        ("gathering", "\"The Upper Tanana natives also appropriate the stores of the muskrat for the roots they "
         "contain.\" This \"muskrat cache\" is mashed and eaten raw, or boiled.", f"{M59} p. 36"),
        ("hunting", "Nabesna, 4 April 1930: at Chief Sam's camp \"Everyone was out of food and were subsisting "
         "largely on muskrats which were none too plentiful.\"", f"{J06} p. 111"),
        ("hunting", "Nabesna, 23 April 1930: the first geese of spring flew down the Nabesna.", f"{J06} p. 122"),
        ("gathering", "Tetling Peter told McKennan of a famine in his father's time: \"The Tetling people by living "
         "largely on muskrats and 'muskrat cache' suffered but few losses.\"", f"{M59} p. 37"),
    ],
    5: [
        ("hunting", "The caribou come back: \"the spring drive appears about the middle of May.\"", f"{M59} p. 32"),
        ("hunting", "Moose Creek, Nabesna, 2 May 1930: the caribou were late, and outside a tent hung the scalp and "
         "horns of a young caribou, good caribou \"medicine\"; the next morning fresh tracks were found.",
         f"{J06} p. 125"),
        ("processing", "Moose Creek, Nabesna, 7 May 1930: \"In front of every tent was a rack laden with strips of "
         "caribou meat drying in the sun, while underneath smoldered a small fire.\"", f"{J06} p. 128"),
        ("hunting", "Since the fur trade, May is the month of \"muskrat shooting in the lakes\"; in 1930 \"every man, "
         "woman, and child old enough to shoot a .22 is out in the morning and in the evening shooting muskrats.\"",
         f"{M59} p. 47; {J06} p. 131"),
        ("gathering", "\"In May, willow buds, plump almost to the bursting point, are occasionally gathered and "
         "boiled\"; and \"the first Hedysarum roots were eagerly sought.\"", f"{M59} p. 37"),
        ("gathering", "\"In late May and early June, duck eggs afford a certain variety of diet.\"", f"{M59} p. 35"),
    ],
    6: [
        ("travel", "Chief Sam's round: \"In the spring when the leaves were coming out they returned to the village. "
         "They would take birch bark and sew it together to make new tents and then wait for the caribou to come "
         "back again.\"", f"{M59} p. 46"),
        ("processing", "Summer meat is cut in long thin strips and dried on racks: \"Due to the many hours of "
         "sunlight, drying takes place in from three to seven days.\"", f"{M59} p. 32"),
        ("hunting", "\"During the summer many ground squirrels are snared.\" Ducks \"are also dried, particularly "
         "at Last Tetling where they are plentiful.\"", f"{M59} pp. 61, 35"),
        ("fishing", "Moose Creek, Nabesna, 2 June 1930: \"Now that the ratting season is over the Indians have "
         "nothing to do but wait for the fishing season, which comes in July.\"", f"{J06} p. 142"),
    ],
    7: [
        ("fishing", "\"Practically all fishing on the upper Tanana is done in July. At this time the whitefish run "
         "from the lakes into the main river and are at their fattest.\"", f"{M59} p. 62"),
        ("fishing", "Weirs of posts and woven branches are built across the streams that drain the lakes, with a "
         "trap of withes, te-an, in the opening, or a hoop dip net, uu, worked from a platform on the weir.",
         f"{M59} p. 62"),
        ("processing", "Chief Sam's round: \"In July whitefish were dried and cached at the Fish Camp.\" The Chisana "
         "and Nabesna people went instead to Fish Lake on the Nabesna for a few weeks of drying whitefish.",
         f"{M59} p. 46"),
        ("gathering", "\"During the summer some berries are gathered and eaten. These are principally "
         "blueberries\"; small stores are kept in baskets in the trees.", f"{M59} pp. 36-37"),
    ],
    8: [
        ("hunting", "Moose hunting matters most \"in the late summer and early fall after the disappearance of the "
         "whitefish and before the coming of the fall drive of caribou\".", f"{M59} p. 34"),
        ("storage", "Chief Sam's round: \"Then the people went moose hunting, caching the meat.\" Formerly most food "
         "was kept in underground caches lined with poles and covered with bark, earth and heavy logs.",
         f"{M59} pp. 46, 32-33"),
        ("hunting", "\"Some sheep meat also is dried during the summer.\"", f"{M59} p. 34"),
    ],
    9: [
        ("hunting", "Sheep are hunted in the summer and fall, and \"some sheep are killed in the fall to provide "
         "skins for winter clothing.\"", f"{M59} p. 34"),
        ("hunting", "McKennan's summary of the year: \"Fishing at well-known sites in July; moose hunting in the "
         "summer; sheep hunting in the fall; then the early winter migration of caribou\".", f"{M59} p. 47"),
    ],
}
UPPER_LEAP = [
    ("processing", "McKennan's intercalary moon is also called the moon when the moose horn peels. \"Another delicacy is the antler while still soft in "
     "the velvet. It is roasted on the fire; the seared velvet is peeled off; and the soft inner portion is eaten "
     "with zest.\"", f"{M59} p. 33"),
]

# Plants used for medicine and other purposes, with no season given (shown on the Subsistence page).
PLANT_USES = [
    ("\"A decoction made from boiling the buds of the cottonwood is drunk to cure colds and other internal "
     "ailments. A liquor made from caribou moss is also drunk for colds.\"", f"{M59} p. 109"),
    ("\"Juniper berries, either raw or cooked, are eaten to relieve internal pains. Old spruce pitch is boiled and "
     "drunk as a remedy for all manner of internal troubles. Fresh pitch is spread on cuts\".", f"{M59} p. 109"),
    ("Tobacco is chewed mixed with the ashes of a birch fungus; the same fungus is the tinder that makes fire "
     "easy to kindle.", f"{M59} pp. 40, 69"),
    ("Birch bark makes household vessels, rimmed with a withe sewn on with spruce root, and the old tents; "
     "the netting of the dip net is twined spruce roots or babiche. McKennan found no other fish nets.", f"{M59} pp. 41, 46, 62-63"),
    ("\"Since moose prefer to browse on young willow shoots, hillsides were periodically burned to provide "
     "feeding places for the animals.\"", f"{M59} p. 49"),
    ("McKennan found no use of Labrador tea on the Tanana; tea, chai, came through Russian sources.",
     f"{M59} p. 38"),
]


def _whose(row):
    """Say whose round a neighboring note describes."""
    act, text, src = row
    if src.startswith("Smith 2020") or text.startswith("Of the"):
        return row
    if "Haynes and Simeone 2007 p. 12" in src or src.startswith("Simeone"):
        return act, "At Tanacross: " + text, src
    return act, "Tanacross neighbors (Mansfield-Ketchumstuk band): " + text, src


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
    ],
    3: [
        ("hunting", "Of the Tanana Valley: \"March was the most critical period of potential annual starvation\"; "
         "\"Crusted snow allowed hunters and dogs to take moose who broke through the snow and could not move "
         "quickly.\"", "Smith 2020 p. 71"),
        ("trapping", "\"Furs caught during the winter were traded in March, payment being made in goods, not cash "
         "(McKennan 1959: 26).\"", "Simeone 1990 p. 63"),
        ("feasting", "In the last week of March the village hosts the Tanacross dog race, with a banquet and a "
         "drawing for positions the evening before.", "Simeone 1990 p. 37"),
    ],
    4: [
        ("travel", "\"By mid April the days are noticeably longer and much warmer.\" The village waits for breakup.",
         "Simeone 1990 p. 38"),
        ("trapping", "In the fur-trade years men trapped lynx, marten, fox and beaver in winter, and \"In the spring "
         "both men and women trapped and hunted muskrats.\"", "Simeone 1990 p. 62"),
        ("hunting", "In the 1970s young men hunted waterfowl in the spring and trapped beaver.",
         "Haynes and Simeone 2007 p. 123"),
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
    ],
}

# The thirteenth moon, when there is one, comes at the end of the year (early fall).
LEAP = [
    ("gathering", "Berries were picked into the early fall: blueberries and low and high bush cranberries.",
     "Simeone 1990 p. 26; Haynes and Simeone 2007 p. 30"),
    ("hunting", "Sheep hunting in the mountains ran from late summer into early fall.",
     "Haynes and Simeone 2007 p. 32"),
]

ACTIVITY_LABEL = {"hunting": "Hunting", "fishing": "Fishing", "trapping": "Trapping", "gathering": "Gathering",
                  "processing": "Preparing food", "storage": "Storing food", "travel": "Moving camp",
                  "feasting": "Feasts, potlatches and gatherings"}


def for_moon(key: str) -> list:
    """The Tetlin Dictionary's sentences for this moon, McKennan's Upper Tanana notes, then the neighbors'."""
    from . import words as tw
    if key == "leap":
        return TETLIN_LEAP + UPPER_LEAP + [_whose(r) for r in LEAP]
    m = tw.BY_KEY.get(key)
    if not m:
        return []
    return (TETLIN.get(m["month"], []) + UPPER.get(m["month"], [])
            + [_whose(r) for r in BY_MONTH.get(m["month"], [])])


def by_moon() -> dict:
    """Notes for every moon key (the shape the pages and tests use)."""
    from . import words as tw
    return {k: for_moon(k) for k in tw.LEAP_ORDER}


# Estimated harvest times for PLANT_USES, in the same order: (when, months, what), or None where no harvest
# season applies. This app's own estimates, not from the sources; always shown marked "estimate" (core/plant_seasons.py).
PLANT_SEASONS = [
    ('April and May for cottonwood buds, before they open; caribou moss when it is free of snow', (4, 5), 'cottonwood buds and caribou moss'),
    ('May to September: pitch when it runs in warm weather, juniper berries in August and September', (5, 6, 7, 8, 9), 'spruce pitch and juniper berries'),
    ('September to March, when the leaves are down and the fungus is easy to see', (9, 10, 11, 12, 1, 2, 3), 'birch fungus'),
    ('June and July, when the bark peels and the ground has thawed', (6, 7), 'birch bark and spruce roots'),
    None,
    None,
]
