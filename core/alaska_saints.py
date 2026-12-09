# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Alaska saints on the Church year page: a card each for the Episcopal (Anglican), Orthodox and Roman Catholic pages.

Each name opens a pop-up with a short biography, why the person matters in Alaska, the feast day and the sources.
Orthodox biographies come from orthodox_data.py (oca.org lives of the saints). Episcopal entries say whether the
person is on the church's calendar, Lesser Feasts and Fasts 2024 (episcopal_data.py); those who are not are marked.
No one who lived or served in Alaska has been canonized or beatified by the Catholic Church, and no formal cause
has been opened for one (checked December 2026), so the Catholic card shows the patron saint of Alaska and the
one Alaska missionary who has been proposed, with his status stated.
"""
from __future__ import annotations

import html
from datetime import date

import streamlit as st

import episcopal_notes as en
import orthodox as ox
import catholic_data as cd
import orthodox_data as od

esc = html.escape
LFF = "Lesser Feasts and Fasts 2024"

# (name, feast, on the calendar?, biography, significance in Alaska, sources)
EPISCOPAL = [
    ("Harriet Bedell, deaconess", "8 January", True, en.FIXED["Harriet Bedell, Deaconess and Missionary, 1969"],
     "From 1916 she worked among the Athabascan people at Stevens Village on the Yukon, and helped found the "
     "Episcopal boarding school at Tanana.", f"{LFF}; Wikipedia, Harriet Bedell"),
    ("Hudson Stuck, priest (1863-1920)", "22 April, with John Muir, in earlier calendars", False,
     "Born in London; came to Alaska in 1904 under Bishop Rowe as Archdeacon of the Yukon, traveling to the "
     "interior villages by dog sled and by the launch Pelican. He co-led the first ascent of Denali on 7 June "
     "1913 and wrote Ten Thousand Miles with a Dog Sled (1914) and The Alaskan Missions of the Episcopal Church "
     "(1920). He died at Fort Yukon on 10 October 1920.",
     "He defended Native people's land, health and food against exploitation, and wrote the first history of "
     "the Episcopal missions in Alaska.",
     "Wikipedia, Hudson Stuck; Stuck 1920. Not in " + LFF),
    ("Peter Trimble Rowe, bishop (1856-1942)", "no feast day", False,
     "Born in Ontario; consecrated on 30 November 1895 as the first Missionary Bishop of Alaska and served until "
     "his death in 1942, traveling his huge diocese by dog sled and boat. He is buried in Sitka.",
     "He founded most of the Episcopal missions, schools and hospitals of the interior, among them St. Matthew's "
     "Hospital at Fairbanks (1904).",
     "Wikipedia, Peter Trimble Rowe; Stuck 1920. Not on the Episcopal calendar"),
]

# (key in orthodox_data, significance in Alaska)
ORTHODOX = [
    ("s_herman_of_alaska", "A monk of the Valaam mission of 1794 who lived on Spruce Island and defended the "
     "Alutiiq people; in 1970 he was the first saint glorified by the Orthodox Church in America."),
    ("s_juvenaly_alaska", "A priest of the 1794 mission, killed on a missionary journey in 1796; remembered as the "
     "first Orthodox martyr in America."),
    ("s_peter_aleut", "A young Unangan (Aleut) or Alutiiq man, martyred in 1815 in Spanish California for "
     "refusing to give up his Orthodox faith."),
    ("s_innocent_of_alaska", "Priest at Unalaska and Sitka, who gave the Unangan language an alphabet and wrote and "
     "translated in it; later the first Orthodox bishop in Alaska and Metropolitan of Moscow."),
    ("s_jacob_netsvetov", "Born in Alaska of a Russian father and an Unangan mother; the first Alaska Native "
     "Orthodox priest, who served at Atka and then on the Yukon and Kuskokwim, at Ikogmiut (Russian Mission)."),
    ("s_tikhon_of_moscow", "Bishop of the Aleutians and Alaska from 1898, then of North America, and later Patriarch "
     "of Moscow."),
    ("s_olga_of_kwethluk", "A Yup'ik midwife of Kwethluk on the Kuskokwim, glorified in 2025 as the first woman "
     "saint of North America and the first Yup'ik saint."),
]


# (name, feast, status, biography, significance in Alaska, sources)
CATHOLIC = [
    ("St. Thérèse of Lisieux, patron saint of Alaska", "1 October", "A canonized saint (1925).",
     next(e["text"] for e in cd.SAINTS if e["key"] == "s_therese_of_lisieux"),
     "In 1925, just before her canonization, Bishop Joseph Crimont, the first Vicar Apostolic of Alaska, placed the "
     "whole Territory under her protection, and she remains the patron saint of the Church in Alaska. The National "
     "Shrine of St. Thérèse on Shrine Island near Juneau was built from 1931 to 1941.",
     "Sky Paschalion; OSV News, 'As Iditarod kicks off, pilgrims find missionary spirit is the Church in Alaska's North Star'; Aleteia, "
     "'5 amazing Catholic sites to visit in Alaska' (2024)"),
    ("Charles John Seghers, archbishop (1839-1886)", "no feast day",
     "Not a saint and not a Servant of God: he is proposed as a martyr, but no formal cause has been opened.",
     "Born in Ghent, Belgium; twice Bishop of Vancouver Island and, between, Archbishop of Oregon City. He visited Sitka, "
     "Kodiak and Unalaska in 1873 and spent fourteen months on the Yukon in 1877-78. In 1886 he set out to found a "
     "Catholic mission in the interior and was shot and killed by a companion, Francis Fuller, near Nulato on "
     "28 November 1886. He was buried at St. Michael; in 1888 his remains were moved to St. Andrew's Cathedral, "
     "Victoria.",
     "Called the 'Apostle of Alaska'. His journeys opened the Catholic missions of the Yukon: the Jesuits he brought "
     "founded Nulato (1887) and Holy Cross (1888).",
     "Wikipedia, Charles John Seghers; Wikipedia, List of American proposed candidates for sainthood; OSV News"),
]


def catholic_card(pp, card) -> str:
    chips = []
    for i, (name, feast, status, bio, why, src) in enumerate(CATHOLIC):
        body = (f"<div class='sd-pop-title'>{esc(name)}</div><div class='sd-pop-text'>{esc(bio)}</div>"
                f"<div class='sd-pop-text'><b>In Alaska.</b> {esc(why)}</div>"
                f"<div class='sd-pop-text'>{esc(status)} " + ("No feast day." if feast == "no feast day" else f"Feast: {esc(feast)}.") + "</div>"
                f"<div class='sd-pop-src'>{esc(src)}</div>")
        label = esc(name) + ("" if feast != "no feast day" else " <span class='sd-muted'>(not a saint)</span>")
        chips.append(pp.pop(label, body, right=i % 3 == 2))
    return card("Alaska saints",
                "<div class='sd-note'>No one who lived or served in Alaska has yet been canonized or beatified by "
                "the Catholic Church, and no formal cause for one has been opened. Shown here are the patron saint "
                "of Alaska and the Alaska missionary most often proposed for sainthood. Click a name for a short "
                "biography.</div>"
                f"<div class='sd-note'>{' · '.join(chips)}</div>")


def _entry(key: str) -> dict:
    return next(e for e in od.SAINTS if e["key"] == key)


def _days(key: str) -> str:
    days = [e for e in od.SAINTS if e["key"] == key and e.get("month")]
    return "; ".join(f"{e['day']} {date(2001, e['month'], 1):%B} (Julian; civil "
                     f"{ox.julian_to_civil(2027, e['month'], e['day']).day} {ox.julian_to_civil(2027, e['month'], e['day']):%B})" for e in days)


def episcopal_card(pp, card) -> str:
    chips = []
    for i, (name, feast, official, bio, why, src) in enumerate(EPISCOPAL):
        status = (f"On the Episcopal calendar ({LFF}): {feast}." if official
                  else f"Not on the Episcopal calendar ({LFF}); {feast}.")
        body = (f"<div class='sd-pop-title'>{esc(name)}</div>"
                + (f"<div class='sd-pop-text'>{esc(bio)}</div>" if bio else "")
                + f"<div class='sd-pop-text'><b>In Alaska.</b> {esc(why)}</div>"
                f"<div class='sd-pop-text'>{esc(status)}</div><div class='sd-pop-src'>{esc(src)}</div>")
        label = esc(name) + ("" if official else " <span class='sd-muted'>(not on the calendar)</span>")
        chips.append(pp.pop(label, body, right=i % 3 == 2))
    return card("Alaska saints and missionaries",
                "<div class='sd-note'>Harriet Bedell, whom the Episcopal Church commemorates for her work in Alaska, "
                "and two Alaska missionaries who are not on its calendar. Click a name for a short biography.</div>"
                f"<div class='sd-note'>{' · '.join(chips)}</div>")


def orthodox_card(pp, card) -> str:
    chips = []
    for i, (key, why) in enumerate(ORTHODOX):
        e = _entry(key)
        src = "; ".join(e.get("sources", [])[:2])
        body = (f"<div class='sd-pop-title'>{esc(e['name'])}</div>"
                f"<div class='sd-pop-text'>{esc(e.get('text', ''))}</div>"
                f"<div class='sd-pop-text'><b>In Alaska.</b> {esc(why)}</div>"
                f"<div class='sd-pop-text'>Feast: {esc(_days(key))}.</div>"
                f"<div class='sd-pop-src'>{esc(src)}</div>")
        chips.append(pp.pop(esc(e["name"]), body, right=i % 3 == 2))
    return card("Saints of Alaska",
                "<div class='sd-note'>The saints of the Orthodox Church in Alaska, all kept by the Diocese of "
                "Sitka and Alaska; most are also remembered together on 24 September (7 October civil), the "
                "Synaxis of All Saints of Alaska. Click a name for a short biography.</div>"
                f"<div class='sd-note'>{' · '.join(chips)}</div>")


def render(kind: str, pp, card) -> None:
    st.html({"episcopal": episcopal_card, "orthodox": orthodox_card, "catholic": catholic_card}[kind](pp, card))
