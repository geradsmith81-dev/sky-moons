# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Subsistence through the moons: hunting, fishing, trapping, gathering, processing and storage.

Each note gives what the source says and where. Sentences in double quotes are the English translations of
Lower Tanana examples exactly as printed in the Lower Tanana Dene Dictionary (LTDD, Kari 2024); other notes are
short summaries in the app's own words. "p." is the printed LTDD page; "MCB p." is a page of Gutoski and Smith
(eds.), The Transformers' Rock Art Panels at Moose Creek Bluff (2026). Speaker and source codes are the LTDD's
(section 3.4 and its references): EA Evelyn Alexander, EF Ellen Frank, HE Hester Evan, MC Moses Charlie,
NC Neil Charlie, PJ Peter John, TC Teddy Charlie, VT Virgil or Vernell Titus, WT Wilson Titus; DMT79, EA88/ElA88,
LA56 (Laura Anderson, According to Mama), ST2009 (Tuttle), Togho83 (Nenana Denayee), WO68 (Olson 1968).

Notes are placed in the moon whose Gregorian months they name. Where a source names only a season, the note is
placed in a moon of that season; that placement is the app's.
"""
from __future__ import annotations

# The yearly round, in general (shown on the How it works page and in the seasonal-round popup).
ROUND = [
    ("If the summer and autumn food quest had gone well, families gathered into winter villages at the mouths of "
     "the Tanana River's tributaries; in poorer seasons they broke into smaller groups across the land. For summer "
     "fishing, winter hunts and autumn fur trapping, families again spread out to smaller camps, and leaders kept "
     "track of where each family was, so that help could be found if one family's luck failed.", "MCB p. 247"),
    ("Moose and caribou were taken with corrals miles long, with snares set in openings; the women herded and the "
     "men waited at the openings. Willow or young-spruce fish traps were used before nets. Furs were trapped for "
     "clothing, potlatch gifts and trade.", "Simmonds 1979, quoted MCB p. 249"),
    ("Food was stored in cellars dug into hillsides and lined with logs: dried meat, dry fish, berries and Indian "
     "potatoes, cooked, packed in birch-bark baskets, sealed with bear grease and sewn shut against mice.",
     "Simmonds 1979, quoted MCB p. 249"),
    ("Rosehips are a staple because they are so common and can be eaten or stored for ten months of the year.",
     "LTDD p. 93"),
]

# key: lt_words moon key. Each entry: (activity, text, source).
BY_MOON = {
    "m01": [
        ("storage", "About Christmas time the chief had the fermented-fish storage pit opened. The fish froze as soon"
         " as it was out of the ground, and everyone filled their sleds.",
         "LA56:11, LTDD p. 423"),
        ("gathering", "In the middle of winter the Indian potato root (troth) had turned sweet; women peeled it and "
         "cooked it in boiling bear grease.",
         "LA56:13, LTDD p. 15"),
        ("storage", "\"they stocked up for the winter\"",
         "LTDD pp. 332, 357"),
        ("fishing", "Burbot were caught through the ice on lines of several baited hooks (ɬeɬ); \"they used to use "
         "bird claw hooks\".",
         "WTitus 1993, LTDD p. 274"),
    ],
    "m02": [
        ("hunting", "Winter caribou fences, and caribou snares: \"an old woman and old man moved back out to the "
         "caribou snares during the winter\".",
         "LTDD pp. 207, 332"),
        ("hunting", "Deep snow every day makes moose easy to catch: \"Too much snow for moose.\"",
         "WT04, LTDD p. 423"),
        ("storage", "Moose hooves were tied up in trees to be found in winter; in starving times they were boiled "
         "into moose-foot soup.",
         "VVT, LTDD p. 327"),
        ("trapping", "Fluffy surface snow (kocheda') shows tracks: \"Little animals like to travel on that kind of "
         "snow, like rabbit, chicken [spruce hen], fox, mink.\"",
         "WT04, LTDD p. 86"),
        ("trapping", "Ptarmigan (dagu) were snared in winter: \"so that is how they fix the snare for ptarmigan\".",
         "HE5, LTDD p. 106"),
    ],
    "m03": [
        ("fishing", "In late winter and spring blackfish gather in large numbers at open water holes, which the Minto"
         " people use in harvesting them.",
         "EA88, LTDD p. 614"),
        ("fishing", "\"In Minto flats at the place of the name 'we found a lake' the people used to spend the winter "
         "(going) for blackfish.\"",
         "LTDD p. 615"),
        ("hunting", "Men hunted marten with dogs, setting out at two or three in the morning to chase the marten and "
         "tree it.",
         "Simmonds 1979, quoted MCB p. 249"),
        ("trapping", "Snares for rabbits: \"onto a birch tree he climbs up and sets snares\".",
         "PJ91-1, LTDD p. 234"),
    ],
    "leap": [
        ("travel", "\"we start moving up after the eagles fly back (March)\": the move toward spring camp.",
         "PJ86, LTDD p. 197"),
        ("fishing", "Blackfish at the open water holes of late winter.",
         "EA88, LTDD p. 614"),
    ],
    "m04": [
        ("trapping", "\"when it starts to turn warm, they set traps for muskrats\"",
         "LTDD p. 86"),
        ("travel", "\"for hunting muskrats they would move back to the downland\"",
         "EF83, LTDD p. 332"),
        ("gathering", "\"in the springtime, after it thaws out they pick low bush cranberries\" (bek'e ch'ughatlghani, "
         "the left-over berries of spring).",
         "EA91, LTDD p. 198"),
    ],
    "m05": [
        ("trapping", "\"they set traps at the lakeshore for muskrat\"",
         "LTDD p. 31"),
        ("gathering", "\"when it is warm in spring we gather birchbark\"",
         "DMT79, LTDD p. 187"),
        ("processing", "\"in spring the fish meat is watery\"",
         "EA91, LTDD p. 336"),
        ("gathering", "As the snow goes, the left-over berries of last year are picked from the bushes (be'ixutlguni): "
         "low bush cranberries, bearberries and rose hips.",
         "LTDD p. 187"),
        ("hunting", "The ruffed grouse (ch'edeɬneni 'one that pounds') drums in the spring evenings, and hunters "
         "listened for where they stayed.",
         "VVT, ViT, LTDD pp. 136, 153"),
    ],
    "m06": [
        ("travel", "Breakup (dęy'): \"when the ice is gone, they go around in boats\".",
         "LTDD pp. 123, 488"),
        ("hunting", "\"in spring, when the black duck is fat, it is delicious\"",
         "ST2009, LTDD p. 264"),
        ("trapping", "When the muskrat season closed, they quit trapping.",
         "LTDD p. 318"),
        ("fishing", "At breakup the fish come in with the high water (ɬuk'a ntayeɬta'i): \"then there are whitefish, "
         "which come in with the water; pike, which come in; suckers, which come in\".",
         "EA91, LTDD p. 345"),
        ("fishing", "Barbed fish arrows were \"used in the spring for pike as they came into the shallow waters of the"
         " lakes to spawn.\"",
         "WO68, LTDD p. 118"),
    ],
    "m07": [
        ("travel", "The move to fish camp: sanh kwnwx, 'fish camp, summer house'.",
         "WO68, LTDD p. 497"),
        ("hunting", "\"in summer when there were summer birds, they would eat them\"; birds and ducks are nesting this "
         "moon.",
         "MC13, LTDD pp. 50, 200"),
        ("hunting", "\"whenever we hunt (moose) in summer, we imitate its call and it comes to us\"",
         "TC92, LTDD p. 159"),
        ("gathering", "\"Maybe in June women would go to the birch trees and to the cottonwood trees with baskets\" to "
         "collect the sap: \"This sap from the birch trees was just sweet but cottonwood was a little "
         "sour.\" It was drunk on the trail where there was no water.",
         "LA56:13-14, LTDD p. 367"),
        ("gathering", "\"Wild rhubarb and celery and plants like this people ate just in the summer. They didn't last "
         "until just about fall.\" Wild rhubarb (guth) was also dried, and its roots were kept with dry "
         "salmon roe.",
         "LA56:13, LTDD pp. 185, 187"),
        ("fishing", "\"In early June people sometimes used bows and arrows to catch whitefish in the early morning "
         "before sunrise.\"",
         "ElA88, LTDD p. 118"),
        ("gathering", "\"grass is growing in June\": sedge (tl'wx) was gathered for grass mats and for the fence of the "
         "fish weir (tl'wx tthek).",
         "LTDD pp. 200, 398"),
    ],
    "m08": [
        ("fishing", "\"when the king salmon come back\": the first king salmon was cooked and shared at a potlatch "
         "(\"Everybody eats.\").",
         "LTDD p. 272; Togho83, LTDD p. 178"),
        ("fishing", "\"we spent all summer staying by the fish nets\"; \"they spent the summer across there with a "
         "dipnet\".",
         "LTDD p. 129; PJ90, LTDD p. 107"),
        ("gathering", "In July, when the young moose's antlers first grow, the juice inside them was burned and eaten.",
         "VT, LTDD p. 106"),
        ("gathering", "\"high bush cranberries in July when they get red then we pick them\"",
         "EA91, LTDD p. 257"),
        ("gathering", "\"in July there's a lot of fireweed\": its name, ch'etth'ena' t'on' tr'eɬ'ani, means 'we gather "
         "dentalia-leaves'.",
         "LTDD p. 455"),
    ],
    "m09": [
        ("fishing", "\"in midsummer or August, the fish fatten up\"; the final fall run, nothdlaghi 'ones that swim "
         "back', is late chum and coho.",
         "EA91, LTDD p. 106; p. 273"),
        ("gathering", "Berries are picked for storing in August, after they get dark; in blueberry season salmonberries"
         " are picked first, though \"it is not possible to store salmonberries\".",
         "EA91, LTDD pp. 504, 227, 120"),
        ("processing", "\"those small round whitefish, we score them across and dry them\"",
         "EA91, LTDD p. 504"),
        ("processing", "Indian ice cream (nonathdlodi): \"Women boiled whole silver salmon and mashed it all together "
         "with blueberries.\" It was also made with lowbush cranberries.",
         "LA56:12, LTDD p. 160"),
        ("gathering", "The berries of late summer: blueberry (jega), salmonberry or cloudberry (nkotl), red currant "
         "(nondenuyi 'dangling caches') and crowberry (ddheɬ noɬt'asr 'mountain it is black').",
         "LTDD pp. 227, 245, 338, 138"),
    ],
    "m10": [
        ("hunting", "\"only when the bull moose were fat, would they hunt them\"; the north wind dries the bull moose's"
         " horns.",
         "LTDD p. 264; ST2009, p. 186"),
        ("hunting", "\"the Minto people would go back up 'end mountain' (Murphy Dome ridge) in the fall\" for caribou.",
         "LTDD p. 207"),
        ("gathering", "\"in the fall in September, we pick rosehips\"; high-bush cranberries are only around falltime.",
         "EA91, LTDD pp. 92, 48"),
        ("fishing", "\"in the fall time the fish are really fat\"",
         "ST2009, LTDD p. 264"),
        ("gathering", "Indian potato (troth) was dug in the fall: \"I picked Indian potatoes last fall\".",
         "LTDD p. 465"),
    ],
    "m11": [
        ("fishing", "\"when the ice is thin during the fall they set traps in the water for blackfish\"",
         "PJ90, LTDD p. 277"),
        ("fishing", "\"when the ice freezes over they would jig with hooks\"; \"after November, they stopped fishing\".",
         "PJ86, LTDD p. 229; p. 318"),
        ("storage", "\"in the fall time, after the ground freezes, they bring them up from storage\"; berries are kept "
         "in the platform cache after they freeze.",
         "EA91, LTDD p. 395; EF83, p. 69"),
        ("trapping", "Autumn fur trapping: families spread out to their trapping camps.",
         "MCB p. 247"),
        ("gathering", "\"after it freezes, we go after bog cranberries on the lake among the red moss\"",
         "EA91, LTDD p. 366"),
        ("gathering", "Women probed the ground with a long pole to find mouse caches of Indian potato roots, some \"as "
         "big as a big basket\": \"The mice got nothing!\"",
         "LA56:13, LTDD p. 15"),
        ("trapping", "\"the beaver builds his house, and then later he puts away his food\"",
         "ST2009, LTDD p. 105"),
    ],
    "m12": [
        ("travel", "Winter villages at the mouths of the tributaries, when the summer and autumn harvest had gone "
         "well.",
         "MCB p. 247"),
        ("storage", "Whitefish grease was boiled off and kept for winter; berries might be put in the grease and "
         "frozen as a delicacy.",
         "WO68, LTDD p. 197"),
        ("hunting", "Black bear: \"as winter approaches, before it goes in den we say that it cleans itself up\".",
         "PJ91-2, LTDD p. 505"),
    ],
}

ACTIVITY_LABEL = {"hunting": "Hunting", "fishing": "Fishing", "trapping": "Trapping", "gathering": "Gathering",
                  "processing": "Preparing food", "storage": "Storing food", "travel": "Moving camp",
                  "medicine": "Medicine", "materials": "Materials and tools"}

# Plants, medicines and materials used through the year, where the source names no season.
PLANTS = [
    ("medicine", "Labrador tea (ch'elok'wy'): lean meat was cooked with a little grease \"and some Hudson Bay tea "
     "leaves.\" Hester Evan: \"ch'edelok'wy' that's a good medicine\", boiled with spruce gum and drunk "
     "for a cold.",
     "LA56:11, HE13, LTDD p. 266"),
    ("medicine", "Sage or wormwood (tth'enh meni): \"Sage prevented colds when dried, powdered and placed in hot "
     "water as a drink.\"",
     "Togho83:3, LTDD p. 73"),
    ("medicine", "Spruce pitch (dzax): \"Women would melt spruce pitch and cool it. This was best for sores, like "
     "from cleaning fish; and for boils besides, and for canoes and for arrows to stick the feathers "
     "on.\" People also chewed good pitch from the uplands.",
     "LA56:20, EF83, LTDD p. 169"),
    ("materials", "Spruce roots (xwyh) were dug and \"they scrape those off with a knife\".",
     "PJ73-2, LTDD pp. 220, 240"),
    ("materials", "Snowshoe frames were grooved and drilled with the snowshoe drill; beaver and porcupine incisors "
     "were used \"for boring holes in wood, particularly the frames of snowshoes.\"",
     "PJ73-1, WO68, LTDD pp. 240, 438"),
    ("materials", "A birch \"with sap and dangling limbs, with four roots\" is \"good for sled\".",
     "LTDD p. 367"),
    ("materials", "\"cottonwood firewood doesn't put out sparks\"",
     "ST2009, LTDD p. 133"),
    ("materials", "Moss and crushed rotten wood lined the baby basket as a diaper, and soft moss was kept for "
     "women's use.",
     "WO68, LTDD p. 460"),
    ("materials", "Skins were named by season: xwyi dheth 'winter skins' and sani dheth 'summer skins'.",
     "LTDD p. 151"),
    ("materials", "The bones of the sucker's head were models for tools: \"That's how they figure out the snowshoe "
     "and canoe, sled.\"",
     "VeT, LTDD p. 431"),
    ("gathering", "Other plants with Lower Tanana names include horsetail or 'goose grass' (xwx guddha'), "
     "watermilfoil or 'muskrat food' (tax gudle'), mushrooms (nen' dzegha' 'land ear') and silverberry"
     " (denbo').",
     "LTDD pp. 185, 170, 79"),
]


# Lower Tanana plant and harvest words used above, each checked on its LTDD page by tools/check_ltdd.py.
FORMS = [
    ("ch'elok'wy'", 266), ("ch'edelok'wy'", 266), ("tth'enh meni", 73), ("dzax", 169), ("xwyh", 220),
    ("xwyi dheth", 151), ("sani dheth", 151), ("xwx guddha'", 185), ("tax gudle'", 185), ("nen' dzegha'", 170),
    ("denbo'", 79), ("guth", 185), ("tl'wx", 398), ("tl'wx tthek", 398), ("ch'etth'ena' t'on' tr'eɬ'ani", 455),
    ("nonathdlodi", 160), ("jega", 227), ("nkotl", 245), ("nondenuyi", 338), ("ddheɬ noɬt'asr", 138),
    ("troth", 407), ("ɬeɬ", 274), ("kocheda'", 86), ("dagu", 106), ("be'ixutlguni", 187), ("ch'edeɬneni", 153),
    ("ɬuk'a ntayeɬta'i", 345),
]


def plants() -> list:
    return PLANTS


def for_moon(key: str) -> list:
    return BY_MOON.get(key, [])


# Estimated harvest times for PLANTS, in the same order: (when, months, what), or None where no harvest
# season applies. This app's own estimates, not from the sources; always shown marked "estimate" (core/plant_seasons.py).
PLANT_SEASONS = [
    ('June to September; leaves can also be picked from under the snow', (6, 7, 8, 9), 'Labrador tea leaves'),
    ('July and August, before it goes to seed', (7, 8), 'sage or wormwood'),
    ('May to August, when the pitch runs in warm weather', (5, 6, 7, 8), 'spruce pitch'),
    ('June to August, once the ground has thawed', (6, 7, 8), 'spruce roots'),
    ('September and October, after the leaves fall', (9, 10), 'birch for snowshoe frames'),
    ('September and October, after the leaves fall', (9, 10), 'birch for sleds'),
    ('March and April, cut and split to dry over the summer', (3, 4), 'cottonwood firewood'),
    ('August and September, picked and dried before freeze-up', (8, 9), 'moss for the baby basket'),
    None,
    None,
    ('May to September: horsetail shoots in May and June, mushrooms and silverberry in August and September', (5, 6, 7, 8, 9), 'horsetail, watermilfoil, mushrooms and silverberry'),
]
