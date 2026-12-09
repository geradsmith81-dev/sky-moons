# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Subsistence through the moons of the Salcha year: hunting, fishing, trapping, gathering, processing, storage.

Each note gives what the source says and where. Sources:
  * Andrews 1975: Elizabeth F. Andrews, Salcha: an Athapaskan band of the Tanana River and its culture (MA thesis,
    University of Alaska), the annual cycle on pp. 69-74, from the Salcha speakers she worked with. The copy used
    for this app is an OCR text, so these notes are summaries in the app's own words, never quotations.
  * Smith 2022: Gerad M. Smith, The Gift of the Middle Tanana, pp. 80-82. Sentences in double quotes are quoted
    exactly.
  * MT lexicon: the Middle Tanana Dene lexicon (line given). Sentences in double quotes are quoted exactly as
    the lexicon prints them, including its spelling; BB is Bessie Barnabus, as recorded in Mertie Baggen's notes
    (MBn); EM is Eva Moffit.
  * Mishler 1986: Craig Mishler, Born With the River: An Ethnographic History of Alaska's Goodpaster and Big Delta
    Indians (Alaska Division of Geological and Geophysical Surveys, Report of Investigations 86-14), chiefly from
    Abraham Luke of the Goodpaster band (Jiiz Cheege). Page numbers are the report's printed pages. The copy used
    is an OCR text; sentences in double quotes were checked against it word for word, and the Middle Tanana words
    in them are spelled as Mishler spells them (the lexicon's spellings are in mt_words.FISH_WORDS).
Notes are placed in the moon whose Gregorian month the source names. The intercalary moon has the notes the
sources give for early fall; that placement is the app's.
"""
from __future__ import annotations

# The yearly round, in general (shown on the Subsistence page and in the seasonal-round pop-up).
ROUND = [
    ("\"The Salcha year was divided roughly into twelve months during which subsistence activities took place. "
     "The activities varied according to natural fluctuations in other parts of the ecosystem.\"",
     "Andrews 1975 p. 69, as quoted in the MT lexicon l. 15572"),
    ("\"The year was divided two general seasons, winter and summer, which were further divided into twelve to "
     "thirteen months of different resource availability periods, rather than fixed solar or lunar periods.\"",
     "Smith 2022 p. 80"),
    ("\"Salmon and moose were entered formally into the naming of the months.\"", "Smith 2022 p. 82"),
    ("\"Small fur-bearing mammals were sought throughout the year between massive game migrations\".",
     "Smith 2022 p. 82"),
    ("The Salcha round covered about 2,400 square miles, from the Wood River in the west to Porcupine Creek in "
     "the Yukon-Tanana uplands in the east, and the Salcha people sometimes hunted together with neighboring "
     "bands such as the Goodpaster people.", "Andrews 1975 p. 69"),
    ("The Goodpaster and Big Delta band, the Salcha people's upriver neighbors, had two semipermanent seasonal "
     "villages 7 miles apart, Goodpaster village and Big Delta village, \"both of which developed economies "
     "strongly focused on fish.\"", "Mishler 1986 p. 15"),
    ("The two villages were lived in for more than six months of the year, and fishing was the main summer and "
     "winter work. Caribou hunting mattered \"only during the early spring and fall, when intervals between "
     "salmon runs prompted a temporary migration into the uplands.\"", "Mishler 1986 pp. 21-22"),
    ("A large moss house, dlaat zhax, held three or four families at the villages. The small skin house, "
     "ch'edheth zhax, could be carried on a toboggan and was useful \"during the spring and fall months, when the "
     "band was constantly on the move hunting caribou, sheep, and moose.\"", "Mishler 1986 pp. 29, 33"),
]

# key: mt_words moon key. Each entry: (activity, text, source).
BY_MOON = {
    "s01": [
        ("hunting", "The year began in September. Much fish had been put away; the work turned to large game: "
         "caribou, moose and sheep. Under the chief's direction the summer fish-camp group broke up and moved.",
         "Andrews 1975 pp. 69-70"),
        ("hunting", "\"In September, bands moved to the caribou fences for upkeep and maintenance in anticipation "
         "of the migrations.\"", "Smith 2022 p. 81"),
        ("processing", "\"she was cutting fish, they had moved back for fall fish already\"",
         "EM9, MT lexicon l. 9997"),
        ("hunting", "\"there he would always stay again during rutting season\"", "MT lexicon l. 4921"),
        ("travel", "\"During the early fall, the Goodpaster and Big Delta people disbanded into small family "
         "units and dispersed up and down the Tanana River as well as cross country.\"", "Mishler 1986 p. 18"),
        ("hunting", "Goodpaster and Big Delta families hunted Dall sheep on Donnelly Dome or Mt. Hayes, moose in "
         "rut around Quartz Lake, or caribou crossing the Tanana southward.", "Mishler 1986 p. 18"),
        ("gathering", "\"in the fall then, they also bring out berries\"", "EM7, MT lexicon l. 13579"),
        ("gathering", "Of the crowberry or juniper berry (ddheł nałt'ees): \"that's like blueberries on a spruce tree in "
         "fall, on ground lots a blueberries on it\"", "EM, MT lexicon l. 18850"),
        ("storage", "Bears were hunted in the fall at Mutton Hill and up the Salcha River, and bear grease was mixed "
         "with berries.", "Andrews 1975 p. 56"),
        ("storage", "Of bears: \"they eat bear, they use it for everything, for tallow, grease, mix with blueberries; "
         "save it for winter\"", "AL4, MT lexicon l. 20474"),
        ("materials", "\"Spears were a summer crafting item, while bows and arrows tended to be crafted in the fall.\"",
         "Smith 2022 p. 86"),
    ],
    "leap": [
        ("hunting", "Caribou drives: everyone helped, and the meat was dried and brought back to camp.",
         "Andrews 1975 p. 70"),
        ("fishing", "Fall fishing went on; łuuge tenh is 'fall frozen fish'.", "Andrews 1975 p. 70; MT lexicon l. 17794"),
    ],
    "s02": [
        ("fishing", "\"A late anadromous fish run was capitalized on in October, a unique event to the Middle "
         "Tanana\".", "Smith 2022 p. 81"),
        ("fishing", "\"freshwater fish retreated from smaller upland streams into the deep-water lowland rivers and "
         "lakes for the winter.\"", "Smith 2022 p. 81"),
        ("hunting", "Some families went to the Goodpaster or Healy Lake country, others to Mutton Hill for caribou "
         "and moose; the women helped drive caribou into the surround.", "Andrews 1975 pp. 70-71"),
        ("processing", "Back at the band camp on the Salcha River, winter gear was made: snowshoes, sleds, toboggans "
         "and clothing.", "Andrews 1975 p. 71"),
        ("fishing", "\"By mid-October, the band reassembled at Big Delta village (Teth Chaege), for the onset of "
         "the chum or dog-salmon runs, that last until early December.\"", "Mishler 1986 p. 18"),
        ("fishing", "Warm springs keep the Tanana open below the Clearwater; the chums spawn on its shallow gravel "
         "bars and were speared from canoes or caught in a trap reaching from shore to a gravel bar. Bears drawn to "
         "the chums at Blue Creek were hunted at the same time.", "Mishler 1986 p. 18"),
        ("gathering", "Wild potato (tsaath): \"sweet potatoes in Oct. hang up in cache, too green June  to Aug., "
         "have pink flowers, roasted or boiled\"", "BB, MT lexicon l. 20556"),
        ("storage", "Wild potato roots dug in the fall were buried in the mud down by the river, ringed with rose "
         "twigs to keep the mice out of the cache.", "Andrews 1975 p. 68"),
    ],
    "s03": [
        ("travel", "The band dispersed: groups of two to six families went out for fresh meat, some as far as the "
         "Little Delta and others to the Wood River.", "Andrews 1975 p. 71"),
        ("hunting", "\"In November, group dispersal followed, where people left in small family groups to find "
         "fresh winter meat, including recently hibernating bears.\"", "Smith 2022 p. 81"),
        ("fishing", "\"fishing  Nov. in open water in Salcha R. Hook made of caribou bone, beaver fur, and 4 white "
         "beeds, throw line into water\"", "BB in MBn, MT lexicon l. 10652"),
        ("fishing", "The chum run at Big Delta lasted from about 1 October to 1 December. With so many chums, Big "
         "Delta village was the band's main winter place, especially for the older people.",
         "Mishler 1986 pp. 18-19"),
        ("feasting", "In the early historic period, large dances with people from Healy Lake and Tanacross were held "
         "at Goodpaster village each November between Thanksgiving and Christmas, with fiddles, guitars, banjos "
         "and accordions, sometimes all night for a week.", "Mishler 1986 p. 45"),
        ("storage", "In November the wild potato cache was dug out and frozen; the thawed roots were cooked with meat "
         "juice.", "Andrews 1975 p. 68"),
    ],
    "s04": [
        ("feasting", "Hunting went on until everyone came back home for feasting, dancing and games; after it the "
         "band dispersed again for the rest of the winter, to the Wood River, Dry Creek and Mutton Hill.",
         "Andrews 1975 p. 71"),
        ("feasting", "\"Groups coalesced again near the winter solstice for a lengthy period of festivities and "
         "feasting.\"", "Smith 2022 p. 81"),
        ("feasting", "The hook game: \"hook pushed through door, guess who it is. Hooks burned in fire and new ones "
         "made next year.\"", "BB, MT lexicon l. 26100"),
        ("storage", "At saa tsidl: \"you tell who; sheep rib, cranberries, for meat they hang bones\".",
         "BB in MBn, MT lexicon l. 25770"),
    ],
    "s05": [
        ("storage", "A time of extreme cold. People lived on cached dry meat and fish, with fresh caribou, moose or "
         "sheep when they could get it.", "Andrews 1975 p. 72"),
        ("trapping", "Ptarmigan and rabbits were snared.", "Andrews 1975 p. 72"),
        ("storage", "\"January, the coldest month, was usually spent in the villages with people using stored "
         "foods.\"", "Smith 2022 p. 81"),
        ("feasting", "Only in this season were the long cycles of creation stories told, of Raven and of the "
         "Traveler, Saatedlech'eeghe.", "Smith 2022 p. 81"),
        ("fishing", "Some kind of freshwater fish trap was used at Goodpaster village in the coldest part of "
         "winter (Mitchell's report of 1902).", "Mishler 1986 p. 15"),
        ("hunting", "Mallards wintered on the open water in front of Goodpaster village; Mitchell saw them at -70°F "
         "in January 1902.", "Mishler 1986 p. 19"),
    ],
    "s06": [
        ("travel", "Some families of the Goodpaster band joined the Salcha people at Mutton Hill; the work was as in "
         "the moon before.", "Andrews 1975 p. 72"),
        ("travel", "\"Families might disperse again in February.\"", "Smith 2022 p. 81"),
        ("hunting", "In February the open water of the Tanana gives off clouds of vapour and draws black ducks that "
         "do not migrate, another winter food.", "Mishler 1986 p. 19"),
    ],
    "s07": [
        ("hunting", "\"March was the most critical period of potential annual starvation; moose hunting was "
         "typically participated in as the month waned.\"", "Smith 2022 p. 81"),
        ("hunting", "\"Crusted snow allowed hunters and dogs to take moose who broke through the snow and could not "
         "move quickly.\"", "Smith 2022 p. 81"),
        ("fishing", "The group at Mutton Hill split into smaller units to find game; in one hard year that the "
         "speakers remembered, people ate bearskin scraps and babiche, and moved to fish through the ice.", "Andrews 1975 p. 72"),
        ("travel", "In late winter or early spring the families at Big Delta village moved back to Goodpaster "
         "village and went on with others to Healy Lake and the heads of the Goodpaster and Healy Rivers, to hunt "
         "caribou around Mt. Harper.", "Mishler 1986 p. 20"),
        ("trapping", "\"For those who did not go caribou hunting, late winter and early spring were the time for "
         "hunting muskrat and beaver in the many lakes around Goodpaster village.\"", "Mishler 1986 p. 21"),
    ],
    "s08": [
        ("fishing", "Goodpaster people sometimes joined the Salcha people on the Salcha River to catch grayling "
         "and burbot (lingcod).", "Andrews 1975 p. 73"),
        ("fishing", "Of the whitefish moon: \"Beginning of warm weather, fish come up, catch easy.\"",
         "BB in MBn, MT lexicon l. 14159"),
        ("trapping", "Around the Little Salcha rabbits were taken until the females began to bear young; ptarmigan "
         "and spruce grouse were hunted.", "Andrews 1975 p. 73"),
        ("gathering", "Birch bark was gathered for canoes, containers and dog packs; clothing was made and mended.",
         "Andrews 1975 p. 73"),
        ("trapping", "Beaver and lynx were taken in baited deadfalls. Muskrats were caught in a small trap like a "
         "salmon trap, set under water at the mouth of the muskrat's tunnel \"as soon as the shore ice "
         "melted.\"", "Mishler 1986 p. 21"),
        ("medicine", "Lowbush cranberries left from the fall were gathered during the thaw and boiled in water as a "
         "medicine taken inside (after Baggen).", "Andrews 1975 p. 66"),
        ("medicine", "Lowbush cranberry (ntl'et): \"in spring cook in water, cured grandchild; put it all over his "
         "skin and drank some\"", "BB, MT lexicon l. 19899"),
        ("gathering", "Winter berries, found mostly on the sandbars near Big Delta, were good in early spring, boiled "
         "and mashed; they were also used as bait for grayling.", "Andrews 1975 pp. 63, 68"),
        ("materials", "\"Spring time they kill the bear, that bear skin is so thin, they use it for raw babiche, for "
         "snowshoes.\"", "AL4, MT lexicon l. 20476"),
    ],
    "s09": [
        ("fishing", "Women looked for willow for the fish traps, and the men built them.", "Andrews 1975 p. 73"),
        ("travel", "The band camp was set up again ahead of summer fish camp.", "Andrews 1975 p. 73"),
        ("gathering", "\"As plants came out of winter dormancy, the new growth was used for fish trap maintenance in "
         "anticipation of the salmon season.\"", "Smith 2022 p. 81"),
        ("hunting", "J. Ray at Healy told the naturalist Olaus Murie in 1921 that \"the caribou came through there "
         "last spring early in May, apparently traveling diagonally across the Tanana Valley in a northerly "
         "direction.\"",
         "Mishler 1986 p. 20"),
        ("hunting", "Geese and black ducks were taken on the lakes, such as Harding Lake, in early May, when the camps "
         "there were getting ready for the summer and fall fish runs.", "Andrews 1975 p. 60"),
        ("gathering", "Wild potato root (Hedysarum alpinum) was especially good in May, usually boiled but often eaten "
         "raw.", "Andrews 1975 p. 68"),
        ("medicine", "A wormwood (Artemisia frigida) was gathered in May at a place called Medicine Hill, a few miles "
         "from the old fish camp. The dried, powdered flower clusters made a hot drink against influenza, and the "
         "soft powdered leaves were put on skin sores.", "Andrews 1975 p. 68"),
    ],
    "s10": [
        ("fishing", "Final preparations for fishing; waterfowl were taken.", "Andrews 1975 p. 73"),
        ("hunting", "Some people \"moved later into the uplands to intercept caribou returning to calve in June.\"",
         "Smith 2022 p. 81"),
        ("gathering", "\"Women and children played an important role in collecting birds and eggs.\"",
         "Smith 2022 p. 81"),
        ("gathering", "In summer moose ribs were used to scrape birch trees for their sap.", "Andrews 1975 p. 54"),
        ("gathering", "\"over there  he was following them as they drew the birch sap into birch baskets\"",
         "BB77, MT lexicon l. 12640"),
        ("gathering", "Wild rhubarb (guuth) was gathered and eaten boiled in early summer.", "Andrews 1975 p. 68"),
        ("trapping", "Beaver were taken and eaten all through the year except in June.", "Andrews 1975 p. 59"),
    ],
    "s11": [
        ("fishing", "Intense fishing at the mouth of the Salcha; the fish were cut, dried and stored. Blueberries "
         "were eagerly picked.", "Andrews 1975 pp. 73-74"),
        ("fishing", "\"Fish were caught using both dipnets and large woven conical willow traps, where fish were "
         "funneled via log weirs.\"", "Smith 2022 p. 81"),
        ("feasting", "The first salmon ceremony: \"the first salmon caught of the season was considered sacred and "
         "consumed communally by all village members\".", "Smith 2022 p. 82"),
        ("fishing", "King salmon were caught at Goodpaster village in July in the uushii ch'elegh, long conical "
         "basket traps of peeled willow tied to a hwtseth, a weir of spruce poles and woven willow across the river "
         "or slough. Each basket belonged to a family and held 30 to 40 salmon.", "Mishler 1986 pp. 15-16"),
        ("fishing", "In 1924 Abraham Luke and his father took 20 barrels of king salmon, 40 fish to a barrel, at a "
         "fish camp less than a mile above Goodpaster village.", "Mishler 1986 p. 15"),
        ("storage", "\"Most of the trapped salmon were stored in an underground cache that could hold 300 to 400 "
         "fish. The fish were allowed to rot and ferment into a delicacy called dzanax.\"", "Mishler 1986 p. 16"),
        ("storage", "Once a slough leaked into the cache and froze the fish; thawed, they tasted fresh. After that "
         "people flooded a cache on purpose to keep fish frozen all winter, and kept another for dzanax, which, "
         "boiled, was also a remedy for flu.", "Mishler 1986 p. 17"),
        ("fishing", "The king salmon run began about the first week of July and ran strongly until about the first "
         "of August. The traps, 8 feet long and 2 feet across, were set by family groups across the Salcha about half "
         "a mile above its mouth.", "Andrews 1975 pp. 60-62"),
        ("storage", "King salmon roe was put up in a bag of two salmon skins sewn together, its seams sealed with hot "
         "ashes, and cached underground.", "Andrews 1975 p. 63"),
        ("gathering", "Blueberries were common and were picked in summer; they were eaten fresh, not mixed with grease "
         "or stored (in later years blueberries were often mixed with grease and stored).", "Andrews 1975 pp. 42, 66"),
    ],
    "s12": [
        ("gathering", "Fishing and berry picking went on, and the men hunted sheep; the July fishing ran on into "
         "August, as the moose and sheep hunting ran into September.", "Andrews 1975 p. 74"),
        ("processing", "\"Late summer was devoted to preparing the fish and gathering edible fruit, vegetable, and "
         "rootstock.\"", "Smith 2022 p. 82"),
        ("hunting", "\"Rabbit drives also occurred at this time.\"", "Smith 2022 p. 82"),
        ("fishing", "In late summer a few people went a short way up Clearwater Creek for silver salmon, where the "
         "clear spring water meets a muddy slough of the Tanana.", "Mishler 1986 p. 18"),
        ("gathering", "Lowbush and bog cranberries were gathered in large quantities in August and stored in big "
         "birch-bark containers; the lowbush cranberry was the one berry sought in quantity and stored.",
         "Andrews 1975 pp. 42, 66"),
        ("gathering", "\"the lowbush  cranberries turned red\"", "MT lexicon l. 19897"),
        ("fishing", "The fall run of dog and silver salmon, from late August, was fished in the Tanana with dipnets of "
         "willow and spruce root, mostly by the women while the men were away hunting. Fish were dried on birch "
         "racks; cottonwood was thought bad luck.", "Andrews 1975 p. 62"),
    ],
}

# Plants and other materials used through the year, not tied to one moon (shown on the Subsistence page).
PLANTS = [
    ("Spruce: pitch boiled with spruce bark in water made a medicine for coughs.", "Andrews 1975 p. 64"),
    ("Of purple spruce pitch: \"the purple one tastes best; they dont have sugar so they eat the way it is\"",
     "EM, MT lexicon l. 11593"),
    ("Birch fungus was gathered from birch trees and burned to ash, which was put in the mouth with tobacco; its "
     "smoke cleared mosquitoes away.", "Andrews 1975 p. 65"),
    ("\"The personal fire kit included flint, pyrite, tinder, and birch fungus, held in a moosehide bag.\"",
     "Smith 2022 p. 77"),
    ("Birch bark served for canoes, baskets, roofs and packs. Of packing meat: \"Better put birchbark, take it off, "
     "put meat inside, tied rope on it.\"", "EM41, MT lexicon l. 12600"),
    ("Willow: one willow (Salix alaxensis) was used for fish traps, and its bark was twisted into string; one other "
     "willow was never used for traps, as that was bad luck.", "Andrews 1975 p. 65"),
    ("Cottonwood was used mostly for making things, but sometimes as firewood; one speaker liked it because it "
     "crackles little when it burns.", "Andrews 1975 p. 65"),
    ("Labrador tea (Hudson Bay tea): the dried leaves made a good tea, the flower clusters were boiled for colds, and "
     "the plant was burned to drive off mosquitoes.", "Andrews 1975 p. 67"),
    ("Hudson Bay tea: \"good for coughs, vaporizer, burnt on top of stove, kills mosquitoes\"",
     "BB, MT lexicon l. 12914"),
    ("Bunchberry was not eaten but was a medicine for red, swollen eyes (after Baggen). Of crowberries: \"Good for "
     "eye medicine. We pick after it get red, we squeeze it in your eye.\"", "Andrews 1975 p. 66; MT lexicon l. 18846"),
    ("Wild iris: the peppery bulb was eaten fresh from the ground and was said to be good for the heart and for "
     "shortness of breath.", "Andrews 1975 p. 67"),
    ("Moss served for diapers, pads and birth beds, and in later years to chink log houses; horsetail made the bed for "
     "a woman in labor.", "Andrews 1975 p. 67"),
    ("Crowberries, raspberries, red currants and rose hips were eaten when found but not gathered in quantity.",
     "Andrews 1975 p. 68"),
    ("A medicine \"made from mineral salt, frozen then melted, drunk for heart\"", "BB, MT lexicon l. 10221"),
    ("Red or purple ochre for paint was sought on caribou hunts in the high country in spring and fall, at a canyon "
     "on Mt. Harper; it was also a trade item.", "Mishler 1986 p. 41"),
    ("\"Ochre was powdered and rolled into large balls with fat and sap, used to color wood and for body paint\"",
     "Smith 2022 p. 78"),
    ("Birch trees for bows and spruce trees for arrows were tended for years before they were cut, and fire was used "
     "to clear brush and renew growth for moose, furbearers and edible plants.", "Smith 2022 pp. 85-86"),
    ("Ground squirrels lived in the hills, not the lowlands; at Mutton Hill they were snared and eaten in quantity.",
     "Andrews 1975 p. 59"),
]

ACTIVITY_LABEL = {"hunting": "Hunting", "fishing": "Fishing", "trapping": "Trapping", "gathering": "Gathering",
                  "medicine": "Medicine", "materials": "Materials and tools",
                  "processing": "Preparing food", "storage": "Storing food", "travel": "Moving camp",
                  "feasting": "Feasts, games and stories"}


def for_moon(key: str) -> list:
    return BY_MOON.get(key, [])


# Estimated harvest times for PLANTS, in the same order: (when, months, what), or None where no harvest
# season applies. This app's own estimates, not from the sources; always shown marked "estimate" (core/plant_seasons.py).
PLANT_SEASONS = [
    ('May to August, when the pitch runs in warm weather', (5, 6, 7, 8), 'spruce pitch'),
    ('May to August, when the pitch runs in warm weather', (5, 6, 7, 8), 'purple spruce pitch'),
    ('September to March, when the leaves are down and the fungus is easy to see', (9, 10, 11, 12, 1, 2, 3), 'birch fungus'),
    None,
    ('June and July, when the bark peels easily', (6, 7), 'birch bark'),
    ('June and July, when the bark slips', (6, 7), 'willow for fish traps and bark string'),
    ('March and April, cut and split to dry over the summer', (3, 4), 'cottonwood'),
    ('June to September; leaves can also be picked from under the snow', (6, 7, 8, 9), 'Labrador tea'),
    ('June to September', (6, 7, 8, 9), 'Hudson Bay tea'),
    ('August and September, when the berries are red', (8, 9), 'bunchberries and crowberries'),
    ('June to August', (6, 7, 8), 'wild iris bulbs'),
    ('June to September: horsetail in June and July, moss in August and September', (6, 7, 8, 9), 'moss and horsetail'),
    ('July to September; rose hips stay on the bushes into winter', (7, 8, 9), 'crowberries, raspberries, red currants and rose hips'),
    None,
    None,
    None,
    None,
    ('May to September, between their winter sleeps', (5, 6, 7, 8, 9), 'ground squirrels'),
]
