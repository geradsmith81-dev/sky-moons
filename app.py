# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Sky Moons: Alaska Native calendars of moons, from NASA JPL astronomy, in several languages.

One app holds every language (languages/<language>/). The reader picks a language at the top of the page; Lower
Tanana (Sky Dodetili) is the default. Everything the languages share (the astronomy, the church calendars, the ADF&G
table, the rock art, the place search) is in core/ and sharedcore/.

Run:  streamlit run app.py
"""
import logging
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "core"), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import streamlit as st  # noqa: E402

st.set_page_config(page_title="Sky Moons", page_icon=os.path.join(HERE, "assets", "sky_moons.png"),
                   layout="wide", initial_sidebar_state="auto")

import desktop as dk  # noqa: E402  (desktop-only controls; inert on the hosted copy)

dk.require_password(st)

import adfg  # noqa: E402
import catholic  # noqa: E402
import church_history  # noqa: E402
import device  # noqa: E402
import languages  # noqa: E402
import locator  # noqa: E402
import places  # noqa: E402

# ---------------------------------------------------------------- language
LANGS = dict(languages.available())
# Widgets whose choices differ from language to language: forgotten when the language changes.
_PER_LANGUAGE = ("start", "crit", "leap", "place_preset", "_last_preset", "yr_year", "ch_year", "ch_calendar",
                 "ch_lesser", "ch_saints", "ch_which", "ox_year", "ox_saints", "adfg_areas")


def _lang_from_url() -> str:
    try:
        v = st.query_params.get("lang", "")
    except Exception:
        v = ""
    return v if v in LANGS else languages.DEFAULT


if "lang" not in st.session_state or st.session_state["lang"] not in LANGS:
    st.session_state["lang"] = _lang_from_url()

_top = st.columns([3, 1])
with _top[1]:
    st.selectbox("Language", list(LANGS), key="lang", format_func=lambda k: LANGS[k],
                 help="Choose the language of the calendar. The moons, their names and the notes change with it.")
lang_id = st.session_state["lang"]
if st.session_state.get("_lang_prev") != lang_id:
    if "_lang_prev" in st.session_state:
        for k in list(st.session_state.keys()):
            if k in _PER_LANGUAGE or k.endswith("_year") or "_moon_" in k:
                del st.session_state[k]
        if st.session_state.get("place_src") == "default":
            st.session_state.pop("place", None)
    st.session_state["_lang_prev"] = lang_id
    try:
        st.query_params["lang"] = lang_id
    except Exception:
        logging.getLogger("skymoons.app").debug("Could not set the language in the address", exc_info=True)

L = languages.load(lang_id)
pack, lunar, pages, theme = L.pack, L.lunar, L.pages, L.theme

theme.apply()
with _top[0]:
    theme.header()

PAGES = {
    "Today": ("Today", pages.render_today),
    "Moon": ("Moon", pages.render_month),
    "Year": ("Year wheel", pages.render_year),
    "Cycle": (pack.PAGE_LABELS["Cycle"], pages.render_cycle),
    "Church": ("Church year", pages.render_church),
    "Harvest": ("Subsistence & ADF&G", pages.render_harvest),
    "Reading": (pack.PAGE_LABELS["Reading"], pages.render_reading),
    "About": ("How it works", pages.render_about),
}


@st.cache_resource(show_spinner="Working out the moons from the NASA JPL ephemeris…", max_entries=96)
def build(lang: str, rules, y0: int, y1: int):
    return languages.load(lang).lunar.build(rules, y0, y1)


# ---------------------------------------------------------------- where the user is
def _browser_tz():
    try:
        return st.context.timezone
    except Exception:          # no browser context (tests) or an older Streamlit: use the starting place
        logging.getLogger("skymoons.app").debug("Browser time zone not available", exc_info=True)
        return None


def _default_place() -> dict:
    p = L.places.PRESETS[0]
    return dict(p, label=p["name"], src="default")


if "place" not in st.session_state:
    st.session_state["place"] = _default_place()
    st.session_state["place_src"] = "default"


def _on_pick():
    v = st.session_state.get("locator")
    p = v.get("pick") if hasattr(v, "get") else getattr(v, "pick", None)
    if not isinstance(p, dict) or "lat" not in p:
        return
    try:
        lat, lon = float(p["lat"]), float(p["lon"])
    except (TypeError, ValueError):
        return
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return
    if p.get("auto") and st.session_state.get("place_src") == "manual":
        return   # the user already chose a place by hand: keep it
    acc = p.get("acc") if isinstance(p.get("acc"), (int, float)) else None
    st.session_state["place"] = locator.place_from_device(lat, lon, acc, _browser_tz())
    st.session_state["place_src"] = "gps"


def _set_manual(pl: dict):
    st.session_state["place"] = dict(pl, src="manual")
    st.session_state["place_src"] = "manual"


page = st.radio("Page", list(PAGES), key="page", horizontal=True, format_func=lambda k: PAGES[k][0],
                label_visibility="collapsed" if not device.phone() else "visible")

_pl = st.session_state["place"]
_how = {"gps": "from your device", "manual": "chosen by you", "default": "starting place"}.get(
    st.session_state.get("place_src"), "")
locator.show(f"📍 {_pl.get('label', _pl['name'])}  ({_how})", auto=False, on_pick=_on_pick)

# ---------------------------------------------------------------- settings
device.switch()
panel = device.input_panel("Settings: place, moon rules, church year, ADF&G seasons")
with panel:
    st.subheader("Your place")
    q = st.text_input("Search for a town or city", key="place_q", placeholder="e.g. Fairbanks, Anchorage, Seattle")
    if q.strip():
        res = places.search(q)
        if res:
            pick = st.selectbox("Matches", range(len(res)), key="place_pick",
                                format_func=lambda i: places.label(res[i]))
            if st.button("Use this place", key="place_use", width="stretch"):
                r = res[pick]
                _set_manual({"name": r["name"], pack.PLACE_FIELD: "", "country": r["country"], "lat": r["lat"],
                             "lon": r["lon"], "tz": r["tz"], "label": places.label(r)})
                st.rerun()
        else:
            st.caption("No town of 15,000+ people by that name. Try a preset below, or enter coordinates.")
    preset_names = [p["name"] for p in L.places.PRESETS]
    pre = st.selectbox(pack.PRESET_LABEL, ["—"] + preset_names, key="place_preset")
    if pre != "—" and st.session_state.get("_last_preset") != pre:
        st.session_state["_last_preset"] = pre
        p = dict(next(x for x in L.places.PRESETS if x["name"] == pre))
        p["label"] = p["name"] + (f" · {p[pack.PLACE_FIELD]}" if p.get(pack.PLACE_FIELD) else "")
        _set_manual(p)
        st.rerun()
    place = st.session_state["place"]
    place.setdefault("label", place["name"])
    with st.expander("Exact coordinates"):
        lat = st.number_input("Latitude (° north, negative = south)", -66.0, 72.0, float(place["lat"]), 0.0001,
                              format="%.4f", key=f"lat_{place['name']}_{place['lat']:.4f}")
        lon = st.number_input("Longitude (° east, negative = west)", -180.0, 180.0, float(place["lon"]), 0.0001,
                              format="%.4f", key=f"lon_{place['name']}_{place['lon']:.4f}")
        place = dict(place, lat=lat, lon=lon)
        st.caption(f"Time zone: {place['tz']}")
    note = pack.place_note(place)
    if note:
        st.caption(note)

    st.subheader("When a moon begins")
    start = st.selectbox("Rule", list(lunar.START_RULES), key="start", format_func=lambda k: lunar.START_RULES[k])
    crit = st.selectbox("Who can see the first crescent", list(lunar.CRITERIA), key="crit",
                        format_func=lambda k: lunar.CRITERIA[k], disabled=start != "crescent")
    leap = st.selectbox("Leap moon", list(lunar.LEAP_RULES), key="leap", format_func=lambda k: lunar.LEAP_RULES[k])

    st.subheader("Church year")
    shown = {"church": False, "orthodox": False, "catholic": False}
    us_on = True
    for key, label, help_text, on in pack.CHURCHES:
        shown[key] = st.toggle(label, value=on, key=f"{key}_{lang_id}", help=help_text)
        if key == "catholic":
            us_on = st.toggle("Follow the dioceses of the United States", value=True, key="cath_us",
                              disabled=not shown["catholic"],
                              help="Epiphany, the Ascension and Corpus Christi on Sundays, as in the Diocese of "
                                   "Fairbanks; off: the dates of the general Roman calendar.")

    st.subheader("ADF&G seasons")
    show_adfg = st.toggle("Show hunting, trapping, fishing and bird seasons", value=bool(adfg.rows()),
                          key="show_adfg", disabled=not adfg.rows())
    adfg_ctx = None
    if show_adfg and adfg.rows():
        groups_all = pack.ADFG["groups"]
        default_groups = list(groups_all) if pack.ADFG["default"] == "all" else list(groups_all)[:1]
        cats = st.multiselect("Kinds", adfg.categories(), default=adfg.categories(), key="adfg_cats",
                              format_func=lambda k: adfg.CATEGORIES.get(k, k))
        groups = st.multiselect("Areas", list(groups_all), default=default_groups, key="adfg_areas")
        residency = st.selectbox("Residency", ["Alaska resident", "Nonresident"], key="adfg_res")
        res_word = "resident" if residency == "Alaska resident" else "nonresident"
        adfg_ctx = {"cats": cats, "groups": groups, "residency": res_word, "area_groups": groups_all,
                    "gap": pack.ADFG["gap"]}

rules = lunar.Rules(lat=round(float(place["lat"]), 4), lon=round(float(place["lon"]), 4), tz=place["tz"],
                    start=start, crit=crit, leap=leap)
today = datetime.now(ZoneInfo(place["tz"])).date()
y_now = lunar.year_of(today)
ctx = {
    "place": place, "rules": rules, "today": today, "church": shown["church"], "orthodox": shown["orthodox"],
    "catholic": shown["catholic"], "adfg": adfg_ctx, "language": lang_id,
    "block": build(lang_id, rules, y_now - 1, y_now + 1),
    "build": lambda y0, y1: build(lang_id, rules, y0, y1),
}
catholic.US = us_on

PAGES[page][1](ctx)

if page == "Church":
    church_history.render(lang_id)

st.html("<div class='sd-beads' role='presentation' style='margin-top:1.2rem'></div>"
        f"<div class='sd-muted' style='font-size:.8rem'>{pack.SOURCES} Rock art: Moose Creek Bluff, after Giddings "
        "1940, in Gutoski and Smith (eds.) 2026. Astronomy: NASA JPL DE440s via Skyfield. Church calendars: BCP 1979 "
        "and Lesser Feasts and Fasts 2024; Alaska Orthodox (Julian) from Sky Paschalion and oca.org; Roman Catholic "
        "from Sky Paschalion with the General Norms and USCCB transfers. Mission history: Williams, \"The Comity "
        "Agreement\", in The Alaska Native Reader (2009). Crescent sightings are predictions; ADF&G seasons are a "
        "convenience copy, and the regulations govern.</div>")

dk.desktop_controls(st)
