# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Roman Catholic year on the Church year page, shared by every language.

The feasts, seasons, saints and summaries come from Sky Paschalion (catholic_data.py); the dates and transfers are
worked out in catholic.py. Each language passes its own pop-up module (pp: pop, moon) and the heading word for the
church year, so the page reads in that language.
"""
from __future__ import annotations

import html
from datetime import timedelta

import streamlit as st

import catholic as ca
import alaska_saints
import church_history

esc = html.escape

MISSIONS = church_history.MISSIONS["catholic"]


def name(pp, item, right: bool = True) -> str:
    """A feast, fast, season or saint: a pop-up with its rank and summary."""
    label = ca.RANK_LABEL.get(item.rank, "")
    obl = " · holy day of obligation" if item.obligation else ""
    body = (f"<div class='sd-pop-title'>{esc(item.name)}</div>"
            f"<div class='sd-pop-text'><b>{esc(label)}</b>{obl}</div>"
            f"<div class='sd-pop-text'>{esc(ca.note(item))}</div>"
            f"<div class='sd-pop-src'>{esc(ca.CREDIT)}</div>")
    return pp.pop(esc(item.name), body, right, cls="sd-cath")


def render_year(today, moons, *, pp, card, language: str, title_word_html: str = "", history=None,
                history_title: str = "The Catholic missions", patronal_note: str = "", us_toggle: bool = False):
    """The Catholic year, moon by moon, for the moons of one year of a language's calendar."""
    us = ca.US
    if us_toggle:
        us = st.toggle("Follow the dioceses of the United States", value=True, key="ch_cath_us",
                       help="Epiphany, the Ascension and Corpus Christi on Sundays, as in the Diocese of Fairbanks. "
                            "Off: the general Roman calendar.")
    word = f" · {title_word_html}" if title_word_html else ""
    st.html(card(f"The Roman Catholic year in the moons{word}",
                 "<div class='sd-note'>The feasts, seasons and saints' days of the Latin Church (Roman Rite), placed "
                 f"in the {esc(language)} moons. Easter is the first Sunday after the ecclesiastical full moon on or "
                 "after 21 March. Feasts that are impeded are moved as the General Norms for the Liturgical Year "
                 "direct (the Annunciation out of Holy Week, for example). "
                 + ("Dates follow the dioceses of the United States, Fairbanks among them: Epiphany, the Ascension "
                    "and Corpus Christi on Sundays. " if us else
                    "Dates follow the general Roman calendar (Epiphany 6 January, the Ascension on Thursday). ")
                 + esc(patronal_note) + (" " if patronal_note else "")
                 + "The color swatch is the liturgical color of the day.</div>"
                 "<div class='sd-note'>Click a name for a short summary. A saint's day that gives way to a Sunday or "
                 "a greater feast is shown in gray.</div>"
                 f"<div class='sd-src'>{esc(ca.CREDIT)}</div>"))
    alaska_saints.render("catholic", pp, card)
    notes = history if history is not None else MISSIONS
    if notes:
        with st.expander(history_title):
            st.html("".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>"
                            for t, s in notes))
    show_saints = st.toggle("Show the saints' days (memorials)", value=True, key="ch_saints")
    for mm in moons:
        rows = []
        for i in range(mm.length):
            d = mm.start + timedelta(days=i)
            day = ca.day(d, us)
            names = []
            for it in day.items:
                if it.kind == "saint" and not show_saints:
                    continue
                if it.kind == "saint" and it.rank not in ("patronal", "us_feast"):
                    nm = name(pp, it)
                    names.append(nm if it.kept else f"<span class='sd-muted'>{nm}</span>")
                    continue
                obl = " <span class='sd-muted'>(holy day of obligation)</span>" if it.obligation else ""
                names.append(f"<span class='sd-tag cath'>{esc(ca.RANK_LABEL.get(it.rank, ''))}</span>"
                             f"{name(pp, it)}{obl}")
            if day.sunday and not any(it.kept and it.kind != "saint" and it.name == day.sunday for it in day.items):
                names.insert(0, esc(day.sunday))
            if names:
                sw = f"<span class='sd-swatch' style='background:{ca.COLOURS[day.colour]}' title='{day.colour}'></span>"
                rows.append(f"<tr{' class=sd-cur' if d == today else ''}><td>{mm.day(d)}</td>"
                            f"<td>{d:%a %d %b}</td><td>{sw}</td><td>{'<br>'.join(names)}</td></tr>")
        season = ca.season(mm.start, us)
        st.html(f"<h4>{mm.pos}. {pp.moon(mm.key)} <span class='sd-muted'>{mm.start:%d %b} – {mm.end:%d %b} · "
                f"{esc(ca.SEASON_NAMES.get(season, ''))} at the start</span></h4>"
                "<table class='sd-table'><tr><th>Day</th><th>Date</th><th></th><th>Roman Catholic</th></tr>"
                f"{''.join(rows)}</table>")
    st.caption("Feast and saint summaries: Sky Paschalion (written for that app). Transfers: General Norms for the "
               "Liturgical Year and the Calendar (1969) and the USCCB. See the Roman Missal and the Liturgy of the "
               "Hours for the Masses and readings.")
