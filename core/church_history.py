# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""How the churches came to Alaska's interior: the Comity Plan and the early missions (shown on the Church year page).

Source: Maria Shaa Tláa Williams, "The Comity Agreement: Missionization of Alaska Native People", in The Alaska Native
Reader: History, Culture, Politics, ed. Maria Shaa Tláa Williams (Duke University Press, 2009), pp. 151-162 (WIL),
and the "Alaska Comity Plan Map, c. 1890", as published by Williams (assets/comity_plan_map_c1890.jpg). The dates are those of Williams's
table "Dates of missions and mission schools in Alaska" (pp. 157-159); only the entries for the Yukon, Tanana and
Koyukuk country are listed here.
"""
from __future__ import annotations

import html
import os

import streamlit as st

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the program folder
MAP = os.path.join(HERE, "assets", "comity_plan_map_c1890.jpg")
SOURCE = ("Williams, \"The Comity Agreement: Missionization of Alaska Native People\", in The Alaska Native Reader "
          "(2009), pp. 151-162")

COMITY = [
    ("In the 1880s, the Presbyterian minister Sheldon Jackson brought the mission boards of the main Protestant "
     "churches together to divide Alaska among them, so that they would not compete for the same people or "
     "regions. This was the Comity Plan, or Comity Agreement, also called the \"Jackson Polity.\" The meeting that "
     "settled it took place in the mid-1880s. Jackson was appointed agent for education in Alaska by the "
     "Department of the Interior in 1885.", "WIL pp. 152-153"),
    ("The Episcopal Church was given the valley of the Yukon, which takes in the Tanana, its tributary, \"where the "
     "Church of England [Anglican], following in the track of the Hudson Bay Company, had planted its missions forty "
     "years before.\" The Presbyterians kept Southeast Alaska, where they had been first, and later took Point "
     "Barrow; the Baptists were given Kodiak and Cook Inlet; the Methodists the Aleutian and Shumagin Islands; the "
     "Moravians the Kuskokwim and Nushagak valleys; and the Congregationalists Cape Prince of Wales.",
     "WIL p. 153, quoting Henry M. Field in Stewart 1908"),
    ("The Roman Catholic Church was not part of the agreement, nor was the Russian Orthodox Church, which had "
     "worked in Alaska since 1794. On the map of about 1890, the Catholic missions hold the lower and middle Yukon, "
     "below the Episcopal country, and Quaker, Covenant and Salvation Army missions appear as well.",
     "WIL pp. 152, 154; Comity Plan map, c. 1890"),
    ("The missions and their schools were supported and paid for by the federal and territorial governments. Most "
     "missions discouraged or forbade Native languages, songs and dances; a few missionaries learned the language, "
     "among them the Episcopal Archdeacon Robert McDonald, who translated the Bible into Gwich'in.",
     "WIL pp. 153-155"),
]

# (year, denomination, place) from Williams's table, Yukon, Tanana and Koyukuk entries only, in her words.
DATES = [
    ("1845", "Russian Orthodox", "Ikogmiut (Russian Mission); moved to St. Michael in 1884"),
    ("1847", "Anglican Church", "Fort Yukon, with the Hudson's Bay Company"),
    ("1862", "Canadian Episcopal (Anglican)", "Fort Yukon"),
    ("1862-63", "Canadian Catholic (Oblate)", "Fort Yukon"),
    ("1872-74", "Canadian Catholic (Oblate)", "Fort Yukon"),
    ("1877", "Catholic", "Nulato"),
    ("1883", "Anglican", "Nuklukayet, near Tanana (Indian day school)"),
    ("1886", "Episcopal", "St. Michael (Rev. Octavius Parker); moved the next year to Anvik, because the Russian "
                          "Orthodox mission was firmly established at St. Michael"),
    ("1886-87", "Catholic", "Father Robaut at Anvik and Father Tosi at Nulato"),
    ("1887", "Episcopal", "Anvik (Rev. John Chapman; formerly the Canadian Anglican Church)"),
    ("1888", "Catholic (Jesuit)", "Holy Cross (Sisters of St. Ann; boarding school built in 1889)"),
    ("1888", "Catholic", "Nelson Island and Nulato"),
    ("1899", "Catholic", "Nulato: the school opens"),
    ("1902", "Catholic", "Fairbanks"),
    ("1906", "Episcopal", "Allakaket, St. John's-in-the-Wilderness, the first mission in the Koyukuk country "
                          "(Williams's table marks this entry \"Catholic(?)\"; St. John's was an Episcopal mission)"),
]

# The missions of each church, shown in a panel under its calendar on the Church year page (WIL pp. 157-159). The
# Yukon, Tanana and Koyukuk entries come from DATES; the earliest Orthodox and the other Episcopal entries of
# Williams's table are added so that each church's list begins where its work in Alaska began.
_FAMILY = {"catholic": ("Catholic", "Canadian Catholic"),
           "episcopal": ("Anglican", "Canadian Episcopal", "Episcopal"),
           "orthodox": ("Russian Orthodox",)}
_EXTRA = {
    "orthodox": [("1794", "Russian Orthodox", "Aleutian Islands (St. Paul's Harbor)"),
                 ("1796", "Russian Orthodox", "Kodiak Island (Three Saints Bay)"),
                 ("1843", "Russian Orthodox", "Sitka (with a school for 100 Native students)"),
                 ("1907", "Russian Orthodox", "Copper Center: a log chapel built about 1907 by local residents on the "
                  "east bank of the Copper River, which the Ahtna attended; there was no resident priest, and it is "
                  "no longer standing", "Sketches of Alaska, \"Copper Center church is a reminder of early "
                  "missionary efforts in Copper River Valley,\" 1 March 2022"),
                 ("1925", "Russian Orthodox", "Cordova: St. Michael the Archangel Church, built with surplus lumber "
                  "from the concrete forms of the U.S. Post Office and Courthouse; many of its icons came from the "
                  "village of Nuchek in 1914-1915", "SAH Archipedia, Saint Michael the Archangel Russian Orthodox "
                  "Church, Cordova")],
    "episcopal": [("1890", "American Episcopal Church", "Point Hope"),
                  # Tanana Valley missions, schools and hospitals before the Second World War
                  ("1894", "Episcopal", "St. James's Mission, Fort Adams, below the mouth of the Tanana: at work by 1894, "
                   "when the Rev. Jules Prevost and Mr. Canham printed a Koyukon hymn booklet there; over five hundred "
                   "baptisms in its register. Moved about twelve miles up the Yukon to the Tanana in 1900",
                   "KAD Introduction; Stuck, The Alaskan Missions of the Episcopal Church (1920), ch. III"),
                  ("1899", "Episcopal", "Mission of Our Saviour, Tanana: built from 1899 (Bishop Rowe and A. A. Selden; "
                   "the church finished in 1903); Miss Harriet Mason from 1902. It later had a school, and a "
                   "hospital built in the summer of 1914 that never had a resident physician",
                   "Stuck, The Alaskan Missions of the Episcopal Church (1920), chs. IV, V, VII; National Register of Historic Places"),
                  ("1903", "Episcopal", "St. Matthew's, Fairbanks: first service by the Rev. Charles E. Rice in 1903; "
                   "the church begun 26 September and first used 16 October 1904; Archdeacon Hudson Stuck from 1904, "
                   "the Rev. Charles E. Betticher from 1905, the Rev. H. Hope Lumpkin 1915-1919",
                   "Alaska Today (1936); Sketches of Alaska, 13 July 2012; Stuck, The Alaskan Missions of the Episcopal Church (1920), chs. VI, VII"),
                  ("1904", "Episcopal", "St. Matthew's Hospital, Fairbanks: opened in September 1904 after Bishop Rowe's "
                   "visit that February; nurses Miss Carter and Miss Farthing; closed in 1915",
                   "Sketches of Alaska, 13 July 2012; Stuck, The Alaskan Missions of the Episcopal Church (1920), chs. V, VI"),
                  ("1907", "Episcopal", "St. Mark's Mission, Nenana: a school begun in the fall of 1907 by Miss Annie "
                   "Cragg Farthing (died 1910), later the Church's boarding school for about forty children from the "
                   "interior, with a small hospital; the Rev. Frederick B. Drane in charge about 1915-1920",
                   "Stuck, The Alaskan Missions of the Episcopal Church (1920), chs. VI, VII; Alaska Today (1936); Sketches of Alaska"),
                  ("1907", "Episcopal", "St. Barnabas's, Chena (the Native village twelve miles below Fairbanks) and "
                   "St. Luke's, Salchaket: begun during the Rev. C. E. Betticher's work in the Tanana Valley "
                   "(1905 to about 1915); their founding years are not given", "Stuck, The Alaskan Missions of the Episcopal Church (1920), chs. VI, VII"),
                  ("1912", "Episcopal", "St. Timothy's, Tanana Crossing (Tanacross): the missionaries arrived on "
                   "25 September 1912, paid for by the alumnae of St. Timothy's School near Baltimore; Miss Margaret "
                   "Graves, Miss Mabel Pick and Miss Celia Wright (1914), Mr. and Mrs. McConnell (about 1920)",
                   "Sketches of Alaska, 10 August 2012; Stuck, The Alaskan Missions of the Episcopal Church (1920), ch. VI"),
                  ("1916", "Episcopal", "Harriet Bedell at Stevens Village (1916-1919), then the Episcopal boarding "
                   "school at Tanana, which closed in the Depression, about 1931",
                   "Wikipedia, Harriet Bedell")],
    "catholic": [("1889", "Catholic", "St. Aloysius Mission, Tanana: 1889-1894", "Diocese of Fairbanks records guide (W-13)"),
                 ("1904", "Catholic (Jesuit)", "Immaculate Conception Church, Fairbanks: built in 1904, the first Catholic "
                  "church in the interior, run by the Jesuits (Fr. Francis Monroe); moved across the Chena River in "
                  "the winter of 1911-12 to be near St. Joseph's Hospital",
                  "Wikipedia, Immaculate Conception Church (Fairbanks); Marquette University, Native guide AK-12; Sketches of Alaska, 18 March 2022"),
                 ("1906", "Catholic", "St. Joseph's Hospital, Fairbanks: opened on Thanksgiving Day 1906 (Fr. Monroe); "
                  "run by the Sisters of St. Anne, then the Benedictine Sisters, and from 1910 the Sisters of "
                  "Providence; closed in June 1968", "Sketches of Alaska, 18 March 2022"),
                 ("1922", "Catholic (Jesuit)", "St. Theresa Mission, Nenana: served by the Jesuits from Fairbanks, 1922-1950",
                  "Marquette University, Native guide AK-12; Diocese of Fairbanks records guide (W-13)")],
}
MISSIONS = {
    kind: [(f"{r[0]} · {r[1]} · {r[2]}.", r[3] if len(r) > 3 else "Williams 2009 pp. 157-159")
           for r in sorted(_EXTRA.get(kind, []) + [r for r in DATES if r[1].startswith(fam)], key=lambda r: r[0])]
    for kind, fam in _FAMILY.items()
}
MISSIONS["episcopal"].insert(2, ("From 1862 the Anglican missionary Robert McDonald, later Archdeacon, worked from Fort "
                                  "Yukon; he learned Gwich'in and translated the Bible into it.", "WIL pp. 153-155"))
MISSION_TITLES = {"catholic": "The Catholic missions", "episcopal": "The Episcopal (Anglican) missions",
                  "orthodox": "The Orthodox missions"}

TREATY = ("Treaty concerning the Cession of the Russian Possessions in North America by his Majesty the Emperor of "
          "all the Russias to the United States of America")
# How the churches differ, shown after the caveat in each panel.
ABOUT = {
    "episcopal": ("Anglican and Episcopal name the same tradition. The Anglican churches are the family that grew from "
                  "the Church of England, the Anglican Communion; the Episcopal Church is its member church in the "
                  "United States. It separated from the Church of England after the American Revolution, completed "
                  "its organization in 1789, and has its own bishops, led by a presiding bishop. It worships from "
                  "its own Book of Common Prayer (the 1979 edition today), which is similar to other Anglican prayer "
                  "books. The missionaries on the Yukon before 1867 were Church of England clergy; after the Treaty, "
                  "the same work in Alaska was carried on by the Episcopal Church.",
                  "Wikipedia, Episcopal Church (United States); WIL pp. 153-158"),
    "orthodox": ("The Orthodox parishes of Alaska form the Orthodox Church in America's Diocese of Sitka and Alaska "
                 "(89 parishes in 2013), with its chancery in Anchorage and St. Michael's Cathedral in Sitka. They "
                 "share the faith and services of the whole OCA, with differences of practice. The Diocese of Alaska "
                 "is the only OCA diocese entirely on the Old (Julian) calendar, so its fixed feasts fall 13 days "
                 "later than in parishes on the New calendar: Christmas is kept on 7 January. It keeps the feasts of "
                 "Alaska's own saints, among them St. Herman, St. Innocent, St. Juvenaly, St. Peter the Aleut, "
                 "St. Jacob Netsvetov and St. Olga of Kwethluk. Its services and texts are also in Alaska Native "
                 "languages, among them Alutiiq, Tlingit and Yup'ik, as well as in English.",
                 "Wikipedia, Orthodox Church in America Diocese of Alaska; OrthoChristian.com, 23 May 2023; "
                 "the saints' sources in the Orthodox calendar of this app"),
}

# Caveats shown at the top of the Episcopal and Orthodox mission panels.
CAVEATS = {
    "episcopal": (f"The Anglican (Church of England) missions were in Alaska before the 1867 {TREATY}: at Fort Yukon "
                  "with the Hudson's Bay Company from 1847, and with Robert McDonald from 1862. After the Treaty, "
                  "their work passed to the Episcopal Church, the Anglican church of the United States. The handover "
                  "took some years: Canadian Anglican clergy kept working on the Yukon, and Williams lists the "
                  "Episcopal mission at Anvik (1887) as \"formerly the Canadian Anglican Church.\" The app shows the "
                  "Episcopal calendar for both.", "WIL pp. 153-158"),
    "orthodox": (f"The Russian Orthodox missions, in Alaska from 1794, stayed with the Russian Orthodox Church after "
                 f"the 1867 {TREATY}. Their diocese, whose seat later moved to San Francisco and then New York, became "
                 "self-governing (autocephalous) in 1970 and took the name Orthodox Church in America. The Alaska "
                 "parishes are now its Diocese of Sitka and Alaska.",
                 "WIL p. 157; oca.org, A History and Introduction of the Orthodox Church in America"),
}


def missions_panel(kind: str) -> None:
    """A folded panel listing the missions of one church (catholic, episcopal or orthodox)."""
    esc = html.escape
    with st.expander(MISSION_TITLES[kind]):
        if kind in CAVEATS:
            t, s = CAVEATS[kind]
            a, b = ABOUT[kind]
            st.html(f"<div class='sd-card'><div class='sd-note'><b>Note.</b> {esc(t)} "
                    f"<span class='sd-src'>({esc(s)})</span></div>"
                    f"<div class='sd-note'><b>{'Anglican and Episcopal' if kind == 'episcopal' else 'Orthodox in Alaska'}.</b> "
                    f"{esc(a)} <span class='sd-src'>({esc(b)})</span></div></div>")
        st.html("".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>"
                        for t, s in MISSIONS[kind]))


# The statement at the top of the Church year page. Gerad Smith's statement for the Tanana apps (8 December 2026),
# corrected against Williams 2009: the Comity Plan was settled in the mid-1880s (not in 1885), and it gave the
# Episcopal Church the valley of the Yukon, of which the Tanana Valley is part.
TANANA_STATEMENT = ("Under the Comity Plan of the mid-1880s, the Protestant mission boards divided Alaska among "
                    "themselves, and the Episcopal Church was given the valley of the Yukon, which includes the Tanana "
                    "Valley. The Episcopal Church provided missions and schools to the Native villages here and is "
                    "considered the traditional church of this area, so its liturgical calendar is included. Other "
                    "Western churches keep the same major holy days on the same dates. The Orthodox Church in Alaska "
                    "follows a different calendar, so its major holy days are also included. The Roman Catholic "
                    "Church was not part of the Comity Plan; the Jesuits made Nulato their first Yukon mission in "
                    "1887 and opened Holy Cross in 1888, and a Catholic mission came to Fairbanks in 1902, so the "
                    "Roman Catholic year can be shown too.")
# Koyukon country (Loyens 1966; Williams 2009).
KOYUKON_STATEMENT = ("Catholic priests visited Nulato from the 1860s, and Archbishop Seghers spent the winter of 1877-78 "
                     "there. The Jesuits made Nulato their first mission on the Yukon in 1887 (Father Tosi), and the "
                     "Lower Koyukon villages have kept the Catholic year since, with Nulato's own feast of Our Lady of "
                     "the Snows, so the Roman Catholic calendar is shown first. The Catholic Church was not part of the "
                     "Comity Plan of the mid-1880s, which gave the valley of the Yukon to the Episcopal Church. "
                     "Upriver, among the Upper Koyukon, the Anglican and then the Episcopal Church worked at "
                     "Nuklukayet, Fort Adams and Tanana from 1883, and later on the Koyukuk at Allakaket (1906), so the "
                     "Episcopal calendar is offered as well. The great feasts fall on the same days in both. The "
                     "Orthodox Church came first: Koyukon people were baptized by Russian priests from the 1840s, at "
                     "St. Michael and from the mission at Ikogmiut (Russian Mission, 1845). It keeps a different "
                     "calendar, so its holy days are also offered.")

INTRO = {
    "koyukon": ("Koyukon country lies where the Catholic and Episcopal missions met: the Jesuits at Nulato on the "
                "lower Koyukon Yukon, the Episcopal Church upriver at Nuklukayet and Tanana and later on the "
                "Koyukuk."),
}
TANANA_INTRO = ("Under the Comity Plan, the Tanana Valley, as part of the valley of the Yukon, was the Episcopal "
                "Church's field.")


def render(lang_id: str):
    esc = html.escape
    intro = INTRO.get(lang_id, TANANA_INTRO)
    notes = "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>" for t, s in COMITY)
    rows = "".join(f"<tr><td>{esc(y)}</td><td>{esc(d)}</td><td>{esc(p)}</td></tr>" for y, d, p in DATES)
    st.html(f"<div class='sd-card'><h3>The churches in the interior: the Comity Plan</h3>"
            f"<div class='sd-note'><b>{esc(intro)}</b></div>{notes}"
            f"<div class='sd-note' style='margin-top:.5rem'><b>Early missions on the Yukon and its rivers</b></div>"
            f"<table class='sd-table'><tr><th>Year</th><th>Church</th><th>Place</th></tr>{rows}</table>"
            f"<div class='sd-src'>Source: {esc(SOURCE)}, table of mission dates, pp. 157-159.</div></div>")
    if os.path.exists(MAP):
        st.image(MAP, caption="Alaska Comity Plan map, c. 1890: the mission fields of each church. Published by Maria Shaa Tláa Williams (2009).", width=520)
