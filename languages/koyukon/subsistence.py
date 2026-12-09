# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Subsistence through the moons of the Koyukon year: hunting, fishing, trapping, gathering, processing, storage.

Each moon lists notes from three sources, each saying whose round it describes:
  * KAD: Jetté and Jones, Koyukon Athabaskan Dictionary (2000), Jetté's notes on the month names and the seasons
    (printed page numbers). Jetté worked at Nulato and Kokrines, 1898-1927.
  * Loyens 1966: William J. Loyens, The Changing Culture of the Nulato Koyukon Indians (PhD dissertation,
    University of Wisconsin, 1966). The Lower Koyukon round at Nulato and the Kaiyuh, pp. 29-50 and 146-154.
    Page ranges are given where the typescript's page numbers are not all legible.
  * Gudgel-Holmes 1991: Dianne Gudgel-Holmes (ed.), Native Place Names of the Kantishna Drainage, Alaska (National
    Park Service), the seasonal cycle of the Kantishna (Upper Koyukon and Lower Tanana) people, pp. 19-29.
Notes are placed in the moon whose Gregorian month the source names (ky_words gives each moon's month); where a
source names only a season, the app places the note in a moon of that season. The four embolismal moons, which
come only in some years, have notes for their season. That placement is the app's.
Text in double quotes is quoted exactly; everything else is a short summary in the app's own words.
"""
from __future__ import annotations

LOY = "Loyens 1966"
GH = "Gudgel-Holmes 1991"

# The yearly round, in general (shown on the Subsistence page and in the seasonal-round pop-up).
ROUND = [
    ("Jetté: the Koyukon \"virtually assume that the series of lunations runs more or less independently from the "
     "successive solar years ... each month, or lunation, has a special name, which generally alludes to some "
     "phenomenon that occurs during it\".", "KAD p. 739"),
    ("The Nulato Lower Koyukon round was \"an alteration between fishing in the Yukon during summer and a retreat to "
     "the Kaiyuh Flats, hills and neighboring creeks for fall hunting, and winter and spring trapping.\"",
     f"{LOY} pp. 146-151"),
    ("Fishing \"was the most important subsistence activity, both in summer and in winter\", with the fish trap in "
     "winter and nets, dip nets and later fish wheels on the Yukon in summer.", f"{LOY} pp. 33-37, 146-151"),
    ("The major food animals \"were fish, caribou, bear, beaver, muskrats, rabbits and birds.\" Older people at "
     "Nulato said that moose were rarely seen there \"long ago.\"", f"{LOY} pp. 33-37"),
    ("After the move to Nulato in the early 1900s, families left by boat in October to hunt and trap in the Kaiyuh, "
     "came back by dog team in late November for the feasts of midwinter, went out again for beaver and muskrat, "
     "and came back by boat for the salmon.", f"{LOY} pp. 153-154"),
    ("In the Kantishna, to the east, the round ran from the late-winter caribou hunt to spring camps for beaver and "
     "muskrat, summer salmon and trading fairs, the fall caribou hunt and late salmon, and winter trapping and "
     "potlatches.", f"{GH} pp. 22-29"),
]

# Notes by moon key. Each entry: (activity, text, source).
NOTES = {
    "m01": [
        ("feasting", "\"They then spent December and part of January at Nulato celebrating the mortuary feast, "
         "attending the Christmas celebrations and visiting both at Kaltag and Koyukuk to assist at feasts for the "
         "dead\".", f"{LOY} pp. 153-154"),
        ("feasting", "The Feast for the Dead, with the stick dance as its high point, was held in midwinter, \"when "
         "food was low in many camps\", with a week of communal feasting.", f"{LOY} pp. 95-97"),
        ("feasting", "In the Kantishna, too, potlatches were held in winter: families traveled long distances for "
         "month-long gatherings in December and January.", f"{GH} pp. 27-29"),
        ("travel", "Jetté: the first month is the \"Month of the return from the [winter nomadic] hunt\".",
         "KAD p. 470"),
    ],
    "m02": [
        ("fishing", "Fishing with the fish trap went on through the winter, under the ice.", f"{LOY} pp. 146-151"),
        ("hunting", "Black bears were taken through the winter at their dens; hunters looked over old dens, which "
         "were often used again, and watched for signs of new ones.", f"{GH} pp. 27-29"),
    ],
    "m03": [
        ("trapping", "A move to the creeks \"to trap beaver in February\".", f"{LOY} pp. 29-30"),
        ("hunting", "In the Kantishna, \"The major event in late winter or early spring was the caribou hunt\", up "
         "the Foraker and McKinley rivers.", f"{GH} pp. 22-24"),
    ],
    "m04": [
        ("travel", "\"Upon completion of the hunt, groups made their way to spring camps in late March or April\".",
         f"{GH} pp. 22-24"),
        ("hunting", "Ptarmigan were the most plentiful birds, \"much hunted and snared\".", f"{LOY} pp. 38-50"),
    ],
    "m05": [
        ("hunting", "Then \"the return to the lakes for the early spring muskrat hunt.\"", f"{LOY} pp. 29-30"),
        ("hunting", "At spring camp beavers and muskrats were taken from lakes that also gave plenty of freshwater "
         "fish. \"By late April or early May, migratory waterfowl began reappearing\".", f"{GH} pp. 22-24"),
    ],
    "m06": [
        ("hunting", "Muskrats were hunted from canoes and shot with bow and arrow; their skins were used for "
         "clothing.", f"{LOY} pp. 38-50"),
        ("hunting", "\"In spring and summer, ducks and geese were shot with blunt arrows and roasted on a stick over "
         "the fire.\"", f"{LOY} pp. 38-50"),
    ],
    "m07": [
        ("travel", "The ice usually left the Muddy and Kantishna rivers in May. Families then left spring camp in "
         "skin boats or canoes; ice jams could cost a family its food, or nearly its life.", f"{GH} pp. 22-24"),
        ("travel", "From the beaver and muskrat camps people came back to Nulato by boat \"in time to prepare for "
         "the salmon fishing on the Yukon.\"", f"{LOY} pp. 153-154"),
    ],
    "m08": [
        ("feasting", "\"Early summer was the time when people attended native trading fairs\"; the nearest for the "
         "Kantishna people was at Noochu Loghoyet, at the mouth of the Tanana.", f"{GH} pp. 22-24"),
        ("fishing", "Some families floated down from spring camp to the summer fish sites, fishing for freshwater "
         "fish on the way.", f"{GH} pp. 24-25"),
    ],
    "m09": [
        ("fishing", "\"Salmon begin to ascend the Yukon River in June, the first ones the king salmon\". The fishing "
         "season \"was very often preceded by a period of short rations.\"", f"{LOY} pp. 33-37"),
        ("fishing", "The season opened with the ceremony of the first fish (Jetté 1911): the first salmon was laid on "
         "the beach and sprinkled with willow twigs dipped in the water, then boiled and shared among the families "
         "in camp.", f"{LOY} pp. 33-37"),
    ],
    "m10": [
        ("fishing", "\"next comes the dog salmon in July\".", f"{LOY} pp. 33-37"),
        ("fishing", "\"Chinook and chum salmon begin to ascend the Kantishna River by mid to late July.\"",
         f"{GH} pp. 24-25"),
        ("hunting", "Those who were not fishing hunted large game in the mountains in summer.", f"{GH} pp. 24-25"),
    ],
    "m11": [
        ("fishing", "\"then the silver salmon in August\".", f"{LOY} pp. 33-37"),
        ("gathering", "\"When berries ripened, they were picked and cached also.\"", f"{GH} pp. 24-25"),
    ],
    "m12": [
        ("fishing", "With the fish wheel (from about 1905-1910) salmon came in faster than a family could empty the "
         "box: an elder remembered a wheel above Kaltag \"just catching lots of dog salmon\".", f"{LOY} pp. 153-154"),
        ("hunting", "\"the fall migration was probably the most important of the annual hunts for the Koyukon\".",
         f"{GH} pp. 25-27"),
    ],
    "m13": [
        ("fishing", "In the Kantishna there was no break in the work until late September and October, when the fall "
         "chum and coho came.", f"{GH} pp. 24-25"),
        ("hunting", "\"Bears were fat and desirable by late fall before they entered hibernation.\"",
         f"{GH} pp. 25-27"),
    ],
    "m14": [
        ("travel", "\"They would leave by boat to hunt and trap in the Kaiyuh region in October\".",
         f"{LOY} pp. 153-154"),
        ("fishing", "Abbie Joseph: \"Just during the freezing up month [October] the last of the salmon would come "
         "with their faces all worn away from traveling over rocks\"; fish were also put away frozen after "
         "freeze-up.", f"{GH} pp. 24-25"),
        ("hunting", "The return \"to the Kaiyuh region, for the fall hunt and the trapping of marten and mink.\"",
         f"{LOY} pp. 29-30"),
    ],
    "m15": [
        ("trapping", "Fox, lynx, marten, mink, weasel, otter, wolf and wolverine were trapped for the trade.",
         f"{LOY} pp. 33-37"),
        ("travel", "\"they returned to Nulato by dogteam in late November.\"", f"{LOY} pp. 153-154"),
        ("hunting", "Hares and ptarmigan helped people through the winter.", f"{GH} pp. 25-27"),
    ],
    "m16": [
        ("feasting", "The Christmas season \"coincides with the aboriginal mid-winter celebrations\"; at Nulato the "
         "women line the trail to the church with ice lanterns, made by freezing colored water around a candle.",
         f"{LOY} pp. 245-249"),
        ("trapping", "A Nulato Catholic \"will seldom leave for his trapping camp or fish camp without first "
         "attending mass\".", f"{LOY} pp. 243-244"),
    ],
}

# Plants as material, with no season given.
PLANT_USES = [
    ("Spruce, alder, birch and willow are the main trees and shrubs of the Lower Koyukon country, \"with the "
     "addition of berries and grasses.\"", f"{LOY} pp. 33-37"),
    ("At the first-fish meal the women wore a cord of twisted willow bark around the neck and wrists (Jetté 1911).",
     f"{LOY} pp. 33-37"),
    ("Fish-trap baskets were made of split wood with straight grains, fitted as slats.", f"{LOY} pp. 153-154"),
]

ACTIVITY_LABEL = {"hunting": "Hunting", "fishing": "Fishing", "trapping": "Trapping", "gathering": "Gathering",
                  "processing": "Preparing food", "storage": "Storing food", "travel": "Moving camp",
                  "feasting": "Feasts, potlatches and gatherings"}


def for_moon(key: str) -> list:
    """The notes for one moon key (m01 .. m16)."""
    return list(NOTES.get(key, []))


def by_moon() -> dict:
    """Notes for every moon key (the shape the pages and tests use)."""
    from . import words as tw
    return {k: for_moon(k) for k in tw.LEAP_ORDER}


# Estimated harvest times for PLANT_USES, in the same order: (when, months, what), or None where no harvest
# season applies. This app's own estimates, not from the sources; always shown marked "estimate" (core/plant_seasons.py).
PLANT_SEASONS = [
    None,
    ('June, when willow bark slips', (6,), 'willow bark'),
    ('April and May, before the fish runs', (4, 5), 'split wood for fish-trap slats'),
]
