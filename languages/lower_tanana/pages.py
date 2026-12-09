# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The pages of Sky Dodetili. Each render_* function takes the context dict built in app.py."""
from __future__ import annotations

import html
import re
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

import streamlit as st

import adfg
import alaska_saints
import catholic_page
import church_history
import device
import episcopal as ep
from . import orthodox_compat as ox
from . import lore
from . import words as lw
from . import lunar
from . import popups as pp
import plant_seasons as ps
import rockart
import sky_engine as se
from . import subsistence as sb
from . import theme
from . import wheel
from sharedcore.ui import month_box
from .theme import card, lt

esc = pp.esc
DAY_HEADS = [w["lt"] for w in lw.WEEKDAYS]
DANCE_THEME = "ch'+l+dzits"
DANCE = ("ch'eldzes", "ch'etoldzes", "ch'etodledzezą́")    # LTDD pp. xlvii, 172-174 (sample page)
RANK_LABEL = {"principal": "Principal Feast", "lord": "Feast of our Lord", "major": "Major Feast", "fast": "Fast",
              "holy_week": "Holy Week"}


# ------------------------------------------------------------------------------------------------ helpers
def _block(ctx, y: int) -> lunar.Block:
    return ctx["build"](y, y)


def _moon_at(ctx, d: date):
    m = ctx["block"].moon_at(d)
    if m is None:
        for y in (d.year, d.year + 1, d.year - 1):
            m = _block(ctx, y).moon_at(d)
            if m:
                break
    return m


def _moon_label(m) -> str:
    return f"{m.pos}. {m.info['lt']} ({m.info['short']}) · {m.start:%d %b} – {m.end:%d %b %Y}"


def _illum(d: date, tz: str) -> tuple[float, bool]:
    noon = datetime.combine(d, time(12), ZoneInfo(tz)).astimezone(timezone.utc)
    f = float(se.moon_illumination([noon])[0])
    el = float(se.moon_elongation([noon])[0])
    return f, el < 180


def _phase_word(f: float, waxing: bool) -> str:
    if f < 0.03:
        return "new moon (no moon seen)"
    if f > 0.97:
        return "full moon"
    if 0.4 <= f <= 0.6:
        return "first quarter (half moon)" if waxing else "last quarter (half moon)"
    if f < 0.5:
        return "waxing crescent" if waxing else "waning crescent"
    return "waxing gibbous" if waxing else "waning gibbous"


def _sun(ctx, d: date) -> str:
    pl = ctx["place"]
    tz = ZoneInfo(pl["tz"])
    a = datetime.combine(d, time(0), tz).astimezone(timezone.utc)
    rises, sets = se.sun_events(pl["lat"], pl["lon"], a, a + timedelta(days=1))
    r = rises[0].astimezone(tz).strftime("%H:%M") if rises else "none"
    s = sets[0].astimezone(tz).strftime("%H:%M") if sets else "none"
    if not rises and not sets:
        return "The Sun does not rise or set today."
    return f"Sunrise {r}, sunset {s} (local time)."


def _sunday_pop(day, right: bool = False) -> str:
    """A Sunday's name: its own note if it has one, otherwise the note on its season."""
    from . import church_notes as cn
    if cn.note(day.sunday):
        return pp.church_day(day.sunday, "sunday", right)
    return pp.season(day.season, right, label_html=esc(day.sunday))


def _church_lines(d: date, short: bool = False, right: bool = False, lesser: bool = True) -> list[str]:
    """The church names of a day, each opening a short summary when clicked."""
    day = ep.day(d)
    out = []
    for name, rank in day.feasts:
        out.append(f"<span class='sd-tag feast'>{esc(RANK_LABEL.get(rank, rank))}</span>"
                   f"{pp.church_day(name, rank, right)}")
    if day.sunday and not any(day.sunday == f[0] for f in day.feasts):
        out.append(_sunday_pop(day, right))
    if short and lesser and not out:
        out += [pp.church_day(n, "lesser", right, trial=t) for n, t in day.lesser[:1]]
    if not short:
        if lesser:
            for name, trial in day.lesser:
                out.append(pp.church_day(name, "lesser", right, trial=trial)
                           + (" <span class='sd-pop-src'>(trial use)</span>" if trial else ""))
        if day.devotion:
            out.append(pp.devotion(day.devotion, right))
        for n in day.notes:
            out.append(f"<span class='sd-pop-src'>{esc(n)}</span>")
    return out


MAJOR_RANKS = ("principal", "lord", "major", "fast")


def _major_lines(d: date, right: bool = False, church: bool = True, orthodox: bool = False) -> list[str]:
    """The Moon page shows only Principal Feasts, Feasts of our Lord, other Major Feasts and the fasts; Sundays,
    Holy Week, commemorations and days of devotion are on the Church year page. For the Alaska Orthodox calendar
    it shows Pascha, the Great Feasts, the fast days and the first day of each great fast."""
    out = []
    if church:
        out += [f"<span class='sd-tag feast'>{esc(RANK_LABEL[r])}</span>{pp.church_day(n, r, right)}"
                for n, r in ep.day(d).feasts if r in MAJOR_RANKS]
    if orthodox:
        od_ = ox.day(d)
        out += [f"<span class='sd-tag ortho'>Orthodox</span>{pp.orthodox(k, r, right, d)}"
                for k, r, _kind in od_.feasts if r in ox.MOON_PAGE]
        out += [f"<span class='sd-tag ortho'>Orthodox</span>{pp.orthodox(k, 'great_fast', right, d, esc(ox.name(k) + ' begins'))}"
                for k in od_.fast_starts if k in ox.GREAT_FASTS]
    return out


def _orthodox_lines(d: date, right: bool = False) -> list[str]:
    """Everything the Alaska Orthodox calendar keeps on a day: feasts, fasts in progress and saints."""
    od_ = ox.day(d)
    out = [f"<span class='sd-tag ortho'>{esc(ox.RANKS.get(r, r))}</span>{pp.orthodox(k, r, right, d)}"
           for k, r, _kind in od_.feasts]
    for k in od_.fasts:
        if k in ox.GREAT_FASTS:
            word = "begins" if k in od_.fast_starts else "continues"
            out.append(f"<i>{pp.orthodox(k, 'great_fast', right, d)} {word}</i>")
    out += [pp.orthodox(k, r, right, d) + (" <span class='sd-pop-src'>(saint of Alaska)</span>"
                                            if ox.is_alaskan(k) else "") for k, r, _n in od_.saints]
    return out


# ------------------------------------------------------------------------------------- sky signs (Cannon 2021)
@st.cache_data(show_spinner=False, max_entries=512)
def _crescent_sign(seen: date, lat: float, lon: float) -> tuple[float | None, str]:
    """Tilt of the first crescent forty minutes after sunset on the evening it was first seen."""
    t0 = datetime.combine(seen, time(12), timezone.utc)
    _, sets = se.sun_events(lat, lon, t0, t0 + timedelta(days=1))
    if not sets:
        return None, ""
    tilt = se.crescent_tilt(sets[0] + timedelta(minutes=40), lat, lon)
    return tilt, se.crescent_reading(tilt)


@st.cache_data(show_spinner=False, max_entries=2048)
def _moon_dog(d: date, lat: float, lon: float, tz: str) -> tuple:
    return tuple(se.moon_companions(d, lat, lon, tz))


WINTER_MONTHS = {10, 11, 12, 1, 2, 3, 4}
READING = {"lying back": "leaning back on its pack, a bowl holding its food: in the old readings a sign of plenty "
                         "and milder weather",
           "standing upright": "standing upright, hunched over or spilling its load: in the old readings a sign of "
                               "cold, snow or lean times",
           "leaning": "between the two, neither lying back nor upright"}


def _crescent_line(m, place) -> str:
    if not m.seen:
        return ""
    tilt, word = _crescent_sign(m.seen, round(float(place["lat"]), 3), round(float(place["lon"]), 3))
    if not word:
        return ""
    pop_ = pp.pop("the crescent signs", pp.sky_body())
    season = ("" if m.seen.month in WINTER_MONTHS else
              " Elders read these signs in the winter months only.")
    return (f"First crescent, evening of {m.seen:%d %b}: {esc(word)} (turned {tilt:.0f}° from lying flat on its back), "
            f"{esc(READING[word])}.{esc(season)} See {pop_}.")


def _dog_line(d: date, place, right: bool = False) -> str:
    comp = _moon_dog(d, round(float(place["lat"]), 3), round(float(place["lon"]), 3), place["tz"])
    if not comp:
        return ""
    name_, sep = comp[0]
    body = (f"<div class='sd-pop-title'>The moon's dog</div><div class='sd-pop-text'>Tonight {esc(name_)} is "
            f"{sep:.1f}° from the moon, in the dark hours as seen from {esc(place.get('name', 'here'))}.</div>"
            + pp.section("What it means", pp._notes(lore.MOON_LORE[3:])))
    return pp.pop(f"moon's dog: {esc(name_)}", body, right)


def _adfg_sel(ctx):
    a = ctx.get("adfg")
    if not a:
        return []
    return adfg.select(a["cats"], a["groups"], a["residency"], a.get("area_groups"))


def _adfg_detail(r: adfg.Row) -> str:
    src = (f"<a href='{html.escape(r.source_url)}' target='_blank' rel='noopener'>{esc(r.source_title)}</a>"
           if r.source_url.startswith("http") else esc(r.source_title))
    page = f", {esc(r.source_page)}" if r.source_page else ""
    bits = [f"<div class='sd-pop-title'>{esc(r.species)}</div>",
            f"<div class='sd-pop-text'><b>Area:</b> {esc(r.area)}</div>",
            f"<div class='sd-pop-text'><b>Who:</b> {esc(r.residency)}" +
            (f" · {esc(r.hunt_type)}" if r.hunt_type else "") + "</div>",
            f"<div class='sd-pop-text'><b>Season:</b> {esc(r.dates_text())}</div>"]
    if r.limit:
        bits.append(f"<div class='sd-pop-text'><b>Limit:</b> {esc(r.limit)}</div>")
    if r.notes:
        bits.append(f"<div class='sd-pop-text'>{esc(r.notes)}</div>")
    bits.append(f"<div class='sd-pop-src'>Source: {src}{page} · {esc(r.reg_year)}</div>")
    return "".join(bits)


def _adfg_line(r: adfg.Row, when: str = "") -> str:
    unc = " <span class='sd-tag feast'>not confirmed</span>" if r.unconfirmed() else ""
    label = esc(r.species)
    lim = f" · {esc(r.limit)}" if r.limit and r.limit != "-" else ""
    return (f"<tr><td>{pp.pop(label, _adfg_detail(r))}{unc}<br><span class='sd-muted'>{esc(r.area)}"
            f"{' · ' + esc(r.hunt_type) if r.hunt_type else ''}</span></td>"
            f"<td>{when or esc(r.dates_text())}{lim}</td></tr>")


def _adfg_table(rows, when=None, folded: bool = True) -> str:
    """Rows grouped by kind; each kind folds open on a click (folded=False shows them all open)."""
    if not rows:
        return "<div class='sd-muted'>None in the table for the chosen areas and kinds.</div>"
    out = []
    for cat in adfg.CATEGORIES:
        rs = [r for r in rows if r.category == cat]
        if rs:
            body = "".join(_adfg_line(r, when(r) if when else "") for r in rs)
            names = ", ".join(dict.fromkeys(_short(r.species) for r in rs))
            if len(names) > 90:
                names = names[:88].rsplit(",", 1)[0] + ", ..."
            out.append(f"<details class='sd-fold'{'' if folded else ' open'}><summary>"
                       f"<b>{esc(adfg.CATEGORIES[cat])}</b> ({len(rs)}) <span class='sd-muted'>{esc(names)}</span>"
                       f"</summary><table class='sd-list sd-adfg'>{body}</table></details>")
    return "".join(out)


def _short(species: str) -> str:
    """'red fox (incl. cross, black, silver)' -> 'red fox'; 'land (river) otter' stays whole."""
    return re.sub(r"\s*\([^)]*\)\s*$", "", species).strip() or species


def _until(d: date):
    def f(r):
        for a, b in r.spans:
            if a <= d <= b:
                return f"until {b:%d %b %Y}"
        return esc(r.dates_text())
    return f


def _subsistence_list(key: str) -> str:
    notes = sb.for_moon(key)
    rows = "".join(f"<div class='sd-note'><b>{esc(sb.ACTIVITY_LABEL.get(a, a))}.</b> {esc(t)} "
                   f"<span class='sd-src'>({esc(s)})</span></div>" for a, t, s in notes)
    rows += ps.moon_html(lw.moon(key)["greg"], sb.PLANT_SEASONS)
    return rows + (f"<div class='sd-muted' style='margin-top:.4rem'>{pp.pop('The yearly round', pp.round_body())}"
                   f" · Notes placed by month name or season; quotations are the dictionary's own English.</div>")


# ------------------------------------------------------------------------------------------------ Today
def render_today(ctx):
    d = ctx["today"]
    m = _moon_at(ctx, d)
    wd = lunar.weekday(d)
    if m is None:
        st.warning("This date is outside the range of the astronomy file.")
        return
    f, waxing = _illum(d, ctx["place"]["tz"])
    dark = d in m.dark_days()
    info = m.info
    moon_pop = pp.moon(m.key, f"{lt(info['lt'], 'sd-lt')}")
    nxt = m.end + timedelta(days=1)
    leap = (" · a leap year (13 moons)" if m.leap_year else " · a common year (12 moons)")
    sighting = ""
    if ctx["rules"].start == "crescent":
        sighting = (f"Day 1 followed the first predicted sighting of the crescent on the evening of {m.seen:%d %B}."
                    if m.seen else "No evening passed the crescent test, so this moon began when the moon before it "
                    "reached 30 days.")
    sky = pp.pop(lt(lw.MOON_WORDS["moon"][0]), pp.sky_body())
    no_moon = pp.pop(lt(lw.MOON_WORDS["dark"][0]), pp.no_moon_body())
    darkline = (f"<div class='sd-note'>{no_moon}: a day with no moon, between moons.</div>" if dark else "")
    wd_pop = pp.weekday(wd["n"], label_html=f"Day {wd['n']}")
    top = (f"<div class='sd-big'>Day {m.day(d)} of {moon_pop}</div>"
           f"<div class='sd-note'>{esc(info['greg'])} · '{esc(info['short'])}' · moon {m.pos} of the year "
           f"{lunar.label(m.year)}{leap}</div>"
           f"<div class='sd-note'><b>{wd_pop}</b> · "
           f"{lt(wd['lt'])} · {esc(wd['eng'])}, {d:%d %B %Y}</div>"
           f"<div class='sd-note'>{sky}: {esc(_phase_word(f, waxing))}, {f * 100:.0f}% lit. "
           f"{esc(sighting)} The next moon begins {nxt:%A %d %B}.</div>{darkline}"
           f"<div class='sd-muted'>{esc(_sun(ctx, d))}</div>")
    signs = [x for x in (_crescent_line(m, ctx["place"]), _dog_line(d, ctx["place"])) if x]
    if signs:
        top += "".join(f"<div class='sd-note'>{x}</div>" for x in signs)
    top += (f"<div class='sd-muted'>In the stars: {pp.pop(lt('Nogheyoli'), pp.stars_body())} · "
            f"{pp.pop('the solstice', pp.solstice_body())}</div>")
    c1, c2 = st.columns([1.35, 1]) if not device.phone() else (st.container(), st.container())
    with c1:
        st.html(card(f"Today · {lt(lw.SUN_WORDS['today'][0])}", top))
        st.html(card("Subsistence this moon", _subsistence_list(m.key)))
    with c2:
        st.html(f"<div style='text-align:center'>{rockart.img(info['motif'], 120)}</div>"
                f"<div class='sd-muted' style='text-align:center'>{esc(rockart.MOTIFS.get(info['motif'], ''))}</div>")
        if ctx.get("adfg"):
            sel = _adfg_sel(ctx)
            if adfg.covers(d):
                op = adfg.open_on(d, sel)
                yr = adfg.year_round(sel)
                body = (_adfg_table(op, _until(d)) +
                        f"<div class='sd-muted' style='margin-top:.4rem'>Also {len(yr)} year-round rows (see the "
                        f"Subsistence &amp; ADF&amp;G page).</div>")
            else:
                body = "<div class='sd-muted'>The table covers 1 January 2026 to 30 June 2027 only.</div>"
            st.html(card("Open seasons today (ADF&amp;G)", body + f"<div class='sd-src'>{esc(adfg.CAVEAT)}</div>"))
        if ctx.get("church"):
            day = ep.day(d)
            lines = "".join(f"<div class='sd-note'>{x}</div>" for x in _church_lines(d, right=True)) or \
                "<div class='sd-muted'>A weekday.</div>"
            st.html(card(f"The church year · {pp.pop(lt('dranhyit'), pp.church_words_body(), right=True)}",
                         f"<div class='sd-note'><b>{pp.season(day.season)}</b> · customary color "
                         f"{esc(day.colour)} · "
                         f"Sunday lectionary Year {ep.lectionary_year(d)}, Daily Office Year {ep.office_year(d)}"
                         f"</div>{lines}"))
        if ctx.get("orthodox"):
            st.html(card(f"Orthodox in Alaska · {pp.pop(esc(ox.julian_label(d)), pp.orthodox_about_body(), right=True)}",
                         "".join(f"<div class='sd-note'>{x}</div>" for x in _orthodox_lines(d, right=True))
                         or "<div class='sd-muted'>No feast or fast today.</div>"))


# ------------------------------------------------------------------------------------------------ Month
def _pick_moon(ctx, key_prefix: str):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    years = list(range(lunar.FIRST_YEAR, lunar.LAST_YEAR + 1))
    y_default = cur.year if cur else today.year
    c1, c2 = st.columns([1, 2.4])
    with c1:
        y = st.selectbox("Year", years, index=years.index(y_default), key=f"{key_prefix}_year",
                         format_func=lunar.label)
    moons = ctx["block"].year(y) if y in ctx["block"].years() else _block(ctx, y).year(y)
    idx = 0
    for i, mm in enumerate(moons):
        if cur and mm.year == cur.year and mm.key == cur.key:
            idx = i
    with c2:
        i = month_box(st, "Moon", list(range(len(moons))), index=idx, key=f"{key_prefix}_moon_{y}",
                      format_func=lambda k: _moon_label(moons[k]))
    return moons[i]


def render_month(ctx):
    m = _pick_moon(ctx, "mo")
    today = ctx["today"]
    days = [m.start + timedelta(days=i) for i in range(m.length)]
    dark = set(m.dark_days())
    sel = _adfg_sel(ctx)
    info = m.info
    st.html(f"<div class='sd-head'>{rockart.img(info['motif'], 64)}<div><div class='sd-big'>"
            f"{pp.moon(m.key, lt(info['lt'], 'sd-lt'))}</div><div class='sd-muted'>{esc(info['greg'])} · "
            f"'{esc(info['short'])}' · {m.length} days · {m.start:%d %b} – {m.end:%d %b %Y} · "
            f"moon {m.pos} of {lunar.label(m.year)}</div></div></div>")
    cl = _crescent_line(m, ctx["place"])
    if cl:
        st.html(f"<div class='sd-note'>{cl}</div>")

    def cell_lines(d: date) -> str:
        out = []
        if ctx.get("church") or ctx.get("orthodox"):
            for x in _major_lines(d, right=d.isoweekday() % 7 > 3, church=bool(ctx.get("church")),
                                  orthodox=bool(ctx.get("orthodox"))):
                out.append(f"<span class='sd-line'>{x}</span>")
        groups: dict = {}
        for r in sel:
            if r.expired:
                continue
            for word, hit in (("opens", r.opens(d)), ("closes", r.closes(d))):
                if hit:
                    groups.setdefault((word, _short(r.species)), []).append(r)
        for (word, sp), rs in groups.items():
            body = "<hr style='margin:.4rem 0'>".join(_adfg_detail(r) for r in rs)
            n = f" ×{len(rs)}" if len(rs) > 1 else ""
            out.append(f"<span class='sd-line'><span class='sd-tag open'>{word}</span>"
                       f"{pp.pop(esc(sp) + n, body, right=d.isoweekday() % 7 > 3)}</span>")
        dog = _dog_line(d, ctx["place"], right=d.isoweekday() % 7 > 3)
        if dog:
            out.append(f"<span class='sd-line'>{dog}</span>")
        if d in dark:
            out.append(f"<span class='sd-line'>{pp.pop('no moon', pp.no_moon_body())}</span>")
        return "".join(out)

    if device.phone():
        rows = []
        for d in days:
            wd = lunar.weekday(d)
            cls = " class='sd-dark'" if d in dark else ""
            cls = " class='sd-today'" if d == today else cls
            rows.append(f"<tr><td{cls}><span class='sd-dn'>{m.day(d)}</span> "
                        f"<b>Day {wd['n']}</b> · {d:%a %d %b}{cell_lines(d)}</td></tr>")
        st.html(f"<table class='sd-list'>{''.join(rows)}</table>")
    else:
        heads = "".join(f"<th>{pp.weekday(n, right=n > 4)}{lt(DAY_HEADS[n - 1])}</th>" for n in range(1, 8))
        lead = days[0].isoweekday() % 7   # Sunday is the first column
        cells = ["<td class='sd-empty'></td>"] * lead
        for d in days:
            cls = []
            if d in dark:
                cls.append("sd-dark")
            if d == today:
                cls.append("sd-today")
            cells.append(f"<td class='{' '.join(cls)}'><span class='sd-dn'>{m.day(d)}</span>"
                         f"<span class='sd-greg'>{d:%a %d %b}</span>{cell_lines(d)}</td>")
        while len(cells) % 7:
            cells.append("<td class='sd-empty'></td>")
        body = "".join("<tr>" + "".join(cells[i:i + 7]) + "</tr>" for i in range(0, len(cells), 7))
        st.html(f"<table class='sd-grid'><tr>{heads}</tr>{body}</table>")
    st.caption("Days run from midnight to midnight. Day 1 of the week is Sunday. Shaded days have no moon. "
               "Click an underlined name for notes. Church days shown here are the Principal Feasts, Feasts of "
               "our Lord, Major Feasts and fasts; Sundays, saints' days and the rest are on the Church year page.")
    c1, c2 = st.columns(2) if not device.phone() else (st.container(), st.container())
    with c1:
        st.html(card("Subsistence this moon", _subsistence_list(m.key)))
    with c2:
        if ctx.get("adfg"):
            rows = adfg.in_span(m.start, m.end, sel)
            st.html(card("ADF&amp;G seasons open during this moon", _adfg_table(rows) +
                         f"<div class='sd-src'>{esc(adfg.CAVEAT)}</div>"))


# ------------------------------------------------------------------------------------------------ Year
def render_year(ctx):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    years = list(range(lunar.FIRST_YEAR, lunar.LAST_YEAR + 1))
    y = st.selectbox("Year", years, index=years.index(cur.year if cur else today.year), key="yr_year",
                     format_func=lunar.label)
    blk = ctx["block"] if y in ctx["block"].years() else _block(ctx, y)
    moons = blk.year(y)
    f, waxing = _illum(today, ctx["place"]["tz"])
    c1, c2 = st.columns([1.1, 1]) if not device.phone() else (st.container(), st.container())
    with c1:
        # st.html sanitises its input and drops inline <svg>, so the wheel goes in as an image
        st.html(wheel.img_tag(moons, today, f, waxing, uid=f"y{y}"))
        st.caption(f"{lunar.label(y)}: {'a leap year of 13 moons' if moons[0].leap_year else 'a common year of 12 moons'}, "
                   f"year {lunar.cycle_year(y)} of the 19-year cycle.")
    with c2:
        rows = []
        for mm in moons:
            seen = ""
            if ctx["rules"].start == "crescent":
                seen = f"seen {mm.seen:%d %b}" if mm.seen else "not sighted"
            cls = " class='sd-cur'" if cur and mm.year == cur.year and mm.key == cur.key else ""
            right = False
            rows.append(f"<tr{cls}><td>{mm.pos}</td><td>{pp.moon(mm.key, right=right)}<br>"
                        f"<span class='sd-muted'>{esc(mm.info['short'])}</span></td>"
                        f"<td>{mm.start:%d %b} – {mm.end:%d %b}<br><span class='sd-muted'>{mm.length} days"
                        f"{' · ' + seen if seen else ''}</span></td></tr>")
        st.html(f"<table class='sd-table'><tr><th>#</th><th>Moon</th><th>Dates</th></tr>{''.join(rows)}</table>")
    st.caption("The rock-art motifs on the wheel are decoration chosen for this app; see How it works.")


# ------------------------------------------------------------------------------------------------ Cycle
def render_cycle(ctx):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    y = cur.year if cur else today.year
    pos = lunar.cycle_year(y)
    start = y - pos + 1
    st.html(card("The 19-year cycle",
                 "<div class='sd-note'>Twelve moons fall about 11 days short of the solar year. To keep the moons "
                 "with their seasons, Sky Dodetili follows the Hebrew calendar's rule: seven years in every 19 "
                 f"(years 3, 6, 8, 11, 14, 17 and 19) receive a thirteenth moon, {lt(lw.LEAP['lt'])} "
                 f"'{esc(lw.LEAP['lit'])}', placed before {lt(lw.moon('m04')['lt'])} (March), where the Hebrew "
                 "calendar adds its second Adar.</div>"))
    circles = []
    for i in range(19):
        yy = start + i
        leap = lunar.cycle_year(yy) in (3, 6, 8, 11, 14, 17, 19)
        now = " now" if yy == y else ""
        circles.append(f"<span class='sd-cycle {'leap' if leap else 'common'}{now}' "
                       f"title='{lunar.label(yy)}'>{i + 1}</span>")
    st.html("<div>" + "".join(circles) + f"</div><div class='sd-muted'>This cycle: {lunar.label(start)} to "
            f"{lunar.label(start + 18)}. Red: leap years. Ringed: this year ({lunar.label(y)}).</div>")
    rows = []
    for yy in range(start, start + 19):
        rows.append(f"<tr{' class=sd-cur' if yy == y else ''}><td>{lunar.cycle_year(yy)}</td>"
                    f"<td>{lunar.label(yy)}</td><td>{'13 moons' if lunar.cycle_year(yy) in (3, 6, 8, 11, 14, 17, 19) else '12 moons'}</td></tr>")
    st.html(f"<table class='sd-table'><tr><th>Year of cycle</th><th>Year</th><th>Moons</th></tr>{''.join(rows)}</table>")


# ------------------------------------------------------------------------------------------------ Church year
CHURCH_INTRO = church_history.TANANA_STATEMENT   # shared by the Tanana languages


def render_church(ctx):
    st.html(card("Why these church calendars", f"<div class='sd-note'>{esc(CHURCH_INTRO)}</div>"))
    choices = {"episcopal": "Episcopal (Anglican)", "orthodox": "Alaska Orthodox", "catholic": "Roman Catholic"}
    which = st.radio("Calendar", list(choices), key="ch_which", horizontal=True,
                     format_func=lambda k: choices[k],
                     help="The Episcopal Church year (Book of Common Prayer 1979, Lesser Feasts and Fasts 2024), "
                          "the Orthodox Church in America as kept in the Diocese of Alaska (Julian calendar), or "
                          "the Roman Catholic year (Latin Church, from Sky Paschalion).")
    if which == "catholic":
        _render_catholic(ctx)
    elif which == "orthodox":
        _render_orthodox(ctx)
    else:
        _render_episcopal(ctx)


def _render_catholic(ctx):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    years = list(range(lunar.FIRST_YEAR, lunar.LAST_YEAR + 1))
    y = st.selectbox("Year", years, index=years.index(cur.year if cur else today.year), key="ch_year",
                     format_func=lunar.label)
    blk = ctx["block"] if y in ctx["block"].years() else _block(ctx, y)
    catholic_page.render_year(today, blk.year(y), pp=pp, card=card, language="Lower Tanana",
                              title_word_html=pp.pop(lt('dranhyit'), pp.church_words_body()), us_toggle=True)


def _render_orthodox(ctx):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    years = list(range(lunar.FIRST_YEAR, lunar.LAST_YEAR + 1))
    y = st.selectbox("Year", years, index=years.index(cur.year if cur else today.year), key="ox_year",
                     format_func=lunar.label)
    blk = ctx["block"] if y in ctx["block"].years() else _block(ctx, y)
    moons = blk.year(y)
    fasts = " · ".join(pp.orthodox(k, "great_fast") for k in ("nativity_fast", "great_lent", "apostles_fast",
                                                               "dormition_fast"))
    st.html(card(f"The Orthodox year in the moons · {pp.pop('about', pp.orthodox_about_body())}",
                 "<div class='sd-note'>The feasts, fasts and saints of the Orthodox Church in America as kept in the "
                 "Diocese of Alaska, on the Julian calendar: Christmas falls on 7 January and Theophany on 19 "
                 "January, and Pascha follows the Julian Paschalion. Each date shows its old-style (Julian) date. "
                 f"Saints of Alaska are marked.</div><div class='sd-note'>The great fasts: {fasts}</div>"))
    alaska_saints.render("orthodox", pp, card)
    church_history.missions_panel("orthodox")
    show_saints = st.toggle("Show the saints' days", value=True, key="ox_saints")
    for mm in moons:
        rows = []
        for i in range(mm.length):
            d = mm.start + timedelta(days=i)
            od_ = ox.day(d)
            names = [f"<span class='sd-tag ortho'>{esc(ox.RANKS.get(r, r))}</span>{pp.orthodox(k, r, d=d)}"
                     for k, r, _kind in od_.feasts]
            names += [f"<i>{pp.orthodox(k, 'great_fast', d=d)} begins</i>" for k in od_.fast_starts
                      if k in ox.GREAT_FASTS]
            if show_saints:
                names += [pp.orthodox(k, r, d=d) + (" <span class='sd-pop-src'>(saint of Alaska)</span>"
                                                     if ox.is_alaskan(k) else "") for k, r, _n in od_.saints]
            if names:
                rows.append(f"<tr{' class=sd-cur' if d == today else ''}><td>{mm.day(d)}</td>"
                            f"<td>{d:%a %d %b}<br><span class='sd-muted'>{esc(ox.julian_label(d))}</span></td>"
                            f"<td>{'<br>'.join(names)}</td></tr>")
        in_fast = sorted({k for i in range(mm.length) for k in ox.day(mm.start + timedelta(days=i)).fasts
                          if k in ox.GREAT_FASTS})
        fl = (" · Fast: " + ", ".join(pp.orthodox(k, "great_fast") for k in in_fast)) if in_fast else ""
        st.html(f"<h4>{mm.pos}. {pp.moon(mm.key)} <span class='sd-muted'>{mm.start:%d %b} – {mm.end:%d %b}</span></h4>"
                f"<div class='sd-note'>{fl.lstrip(' ·')}</div><table class='sd-table'>{''.join(rows)}</table>")
    st.caption("Feasts, fasts and saints as in Sky Paschalion for the Orthodox Church in America, with the Julian "
               "calendar of the Diocese of Alaska, and the saints of Alaska from the Orthodox Church in America. "
               "The weekly Wednesday and Friday fasts are not shown.")


def _render_episcopal(ctx):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    years = list(range(lunar.FIRST_YEAR, lunar.LAST_YEAR + 1))
    y = st.selectbox("Year", years, index=years.index(cur.year if cur else today.year), key="ch_year",
                     format_func=lunar.label)
    blk = ctx["block"] if y in ctx["block"].years() else _block(ctx, y)
    moons = blk.year(y)
    st.html(card(f"The Episcopal Church year in the moons · {pp.pop(lt('dranhyit'), pp.church_words_body())}",
                 "<div class='sd-note'>Principal Feasts, Feasts of our Lord, other Major Feasts and the fasts of the "
                 "Book of Common Prayer (1979), with the commemorations of Lesser Feasts and Fasts 2024, placed in "
                 "the Lower Tanana moons. Easter is the first Sunday after the ecclesiastical full moon on or after "
                 "21 March. Colors are the customary ones and vary between parishes.</div>"))
    from . import church_notes as cn
    chips = " · ".join(f"<span class='sd-swatch' style='background:{ep.COLOURS.get(cn.SEASONS[s][0].split()[0], '#ccc')}'>"
                       f"</span>{pp.season(s)}" for s in cn.SEASONS)
    st.html(card("The holy seasons", f"<div class='sd-note'>{chips}</div><div class='sd-muted'>Click a season, "
                 "feast, fast or saint for a short note.</div>"))
    alaska_saints.render("episcopal", pp, card)
    church_history.missions_panel("episcopal")
    show_lesser = st.toggle("Show the lesser feasts (commemorations of saints)", value=True, key="ch_lesser")
    for mm in moons:
        rows = []
        seasons = []
        for i in range(mm.length):
            d = mm.start + timedelta(days=i)
            day = ep.day(d)
            if day.season not in seasons:
                seasons.append(day.season)
            names = [f"<span class='sd-tag feast'>{esc(RANK_LABEL.get(r, r))}</span>{pp.church_day(n, r)}"
                     for n, r in day.feasts]
            if day.sunday and not any(day.sunday == n for n, _ in day.feasts):
                names.append(_sunday_pop(day))
            if show_lesser:
                names += [pp.church_day(n, "lesser", trial=t) + (" (trial use)" if t else "") for n, t in day.lesser]
            if names:
                rows.append(f"<tr{' class=sd-cur' if d == today else ''}><td>{mm.day(d)}</td>"
                            f"<td>{d:%a %d %b}</td><td>{'<br>'.join(names)}</td></tr>")
        sea = " · ".join(pp.season(s) for s in seasons)
        st.html(f"<h4>{mm.pos}. {pp.moon(mm.key)} <span class='sd-muted'>{mm.start:%d %b} – {mm.end:%d %b}</span></h4>"
                f"<div class='sd-note'>Season: {sea}</div>"
                f"<table class='sd-table'>{''.join(rows)}</table>")
    st.caption("Names and dates: The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024 (The Episcopal "
               "Church). Only names and dates are given; see the books for collects and readings.")


# ------------------------------------------------------------------------------------------------ Harvest & ADF&G
def render_harvest(ctx):
    st.html(card("The yearly round", "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span>"
                                             f"</div>" for t, s in sb.ROUND)))
    st.html(card("Plants, medicine and materials", "".join(
        f"<div class='sd-note'><b>{esc(sb.ACTIVITY_LABEL.get(a, a))}.</b> {esc(t)} <span class='sd-src'>({esc(s)})"
        f"</span></div>{ps.line(est)}" for (a, t, s), est in zip(sb.plants(), sb.PLANT_SEASONS))
        + f"<div class='sd-muted'>{esc(ps.NOTE)} The estimated harvests are also listed under each moon below, "
          "with the seasonal plant harvests that the sources give.</div>"))
    tabs = st.tabs(["Subsistence by moon", "ADF&G seasons"])
    with tabs[0]:
        for key in lw.LEAP_ORDER:
            mm = lw.moon(key)
            st.html(card(f"{rockart.img(mm['motif'], 34)} {pp.moon(key)} · {esc(mm['greg'])}",
                         _subsistence_list(key)))
    with tabs[1]:
        if not adfg.rows():
            st.info("The ADF&G table is not included in this copy.")
            return
        a = ctx.get("adfg") or {"cats": None, "groups": None, "residency": None}
        sel = adfg.select(a["cats"], a["groups"], a["residency"], a.get("area_groups"))
        st.html(f"<div class='sd-src'>{esc(adfg.CAVEAT)}</div>")
        st.html(_adfg_table([r for r in sel if not r.expired], folded=False))
        old = [r for r in sel if r.expired]
        if old:
            with st.expander(f"2026 actions that have ended ({len(old)})"):
                st.html(_adfg_table(old))
        st.caption("Regulatory year 1 July 2026 to 30 June 2027 (sport fishing: calendar year 2026). Compiled "
                   "8 December 2026; open questions and emergency orders are listed in docs/ADFG_SOURCES.md.")


# ------------------------------------------------------------------------------------------------ Reading LT
def render_reading(ctx):
    st.html(card("Reading Lower Tanana",
                 "<div class='sd-note'>Lower Tanana (Dene, ISO 639-3 taa) is written in the alphabet of the Lower "
                 "Tanana Dene Dictionary (Kari 2024). A few letters differ from English: <b>ɬ</b> is a voiceless "
                 "l (air past the sides of the tongue); <b>'</b> is a glottal stop, a catch in the throat, and after "
                 "a consonant (t', ts', ch') it marks an ejective, a popped sound; <b>x</b> is the rough sound of "
                 "German ach, and <b>gh</b> its voiced partner; <b>w</b> between consonants is a short vowel, as "
                 "the u in 'put'; doubled letters such as <b>ddh</b> and <b>tth</b> are single sounds made with the "
                 "tongue between the teeth. A vowel with a hook and an accent (ą́) is nasal, with the high "
                 "negative tone of 'not' verbs.</div>"))
    cells = "".join(f"<div><span class='sd-letter' lang='taa'>{esc(a)}</span>{lt(ex)} '{esc(g)}'<br>"
                    f"<span class='sd-muted'>{esc(n)}</span></div>" for a, ex, g, n in lw.ALPHABET)
    st.html(f"<div class='sd-alpha'>{cells}</div>")
    st.html(card("How a dictionary entry is laid out (LTDD section 5)",
                 "<div class='sd-note'>The dictionary is arranged by roots, not by whole words, in 33 sections in "
                 f"this order: <span lang='taa'>{esc(lw.SECTION_ORDER)}</span>. Pairs of sounds that alternate in "
                 "the language share a section (dh/th, gh/x, l/ɬ, y/s, z/s, zr/sr).</div>"
                 "<div class='sd-note'>The top line of an entry gives the root in bold, its reconstructed "
                 "Proto-Dene form after an asterisk, a short tag definition between slashes, and a root type "
                 "(√ a root, @ an affix); some entries add a Navajo cognate.</div>"
                 "<div class='sd-note'>Verbs are listed as verb themes in an abstract form, for example "
                 f"{lt(DANCE_THEME)} (op-rev.) 'to dance', followed by the stem sets for each mode and aspect, "
                 f"examples and sometimes a full paradigm: {lt(DANCE[0])} 'he is dancing', "
                 f"{lt(DANCE[1])} 'he will dance', {lt(DANCE[2])} 'he will not dance'.</div>"
                 "<div class='sd-note'>Each example carries the code of its speaker or source (for example PJ86, "
                 "Peter John 1986) and, where it matters, a dialect label: MN Minto-Nenana, C Chena, T Toklat. "
                 "Nouns and other words that do not pass through the verb template (simplex words) sit beside "
                 "the verbs (complex words) under the same root.</div>"
                 "<div class='sd-src'>Summarized from Kari 2024, section 5 (pp. xlvi–xlix) and the sample page from "
                 "the dz section (pp. 172–174).</div>"))
    vocab = [("Moons", [(x["lt"], x["short"], x["page"]) for x in [lw.moon(k) for k in lw.LEAP_ORDER]]),
             ("Days", [(w["lt"], f"Day {w['n']}, {w['eng']}" + (f" (lit. '{w['lit']}')" if w.get("lit") else ""),
                        w["page"]) for w in lw.WEEKDAYS]),
             ("The moon and sun", [v for v in lw.MOON_WORDS.values()] + [v for v in lw.SUN_WORDS.values()]),
             ("Seasons", [(v["lt"], v["eng"], v["page"]) for v in lw.SEASONS.values()])]
    for title, rows in vocab:
        body = "".join(f"<tr><td>{lt(a)}</td><td>{esc(b)}</td><td class='sd-muted'>p. {c}</td></tr>"
                       for a, b, c in rows)
        st.html(f"<h4>{esc(title)}</h4><table class='sd-table'>{body}</table>")
    st.caption("All Lower Tanana words in this app are from the Lower Tanana Dene Dictionary (Kari 2024); page "
               "numbers are the printed pages.")


# ------------------------------------------------------------------------------------------------ About
def render_about(ctx):
    r = ctx["rules"]
    st.html(card("How Sky Dodetili works",
                 "<div class='sd-note'><b>Moons.</b> Each moon begins at the place chosen in the settings. With "
                 "the first-crescent rule (the default) the moon's Day 1 is the day after the evening on which the "
                 "young crescent is first predicted visible (Yallop's test, NASA JPL DE440s ephemeris). In the far "
                 "north the young moon often sets before the sun in late summer and autumn; when no evening "
                 "passes the test, the moon is given 30 days. With the dark-moon rule, Day 1 is the day after the "
                 "astronomical new moon. A moon always has 29 or 30 days.</div>"
                 "<div class='sd-note'><b>Years.</b> The year begins with the winter-solstice moon, "
                 f"{lt(lw.moon('m01')['lt'])} 'the sun is carried back into the water', and is named by the "
                 "Gregorian years it spans. Leap years follow the Hebrew calendar's 19-year cycle (or, if chosen, "
                 "its spring rule): the thirteenth moon, the eagles-return moon, goes before the March moon.</div>"
                 "<div class='sd-note'><b>Weeks.</b> Days are numbered Day 1 (Sunday) to Day 7 (Saturday). The "
                 "Lower Tanana day names themselves count from Monday: Tuesday is the 'second day'.</div>"
                 "<div class='sd-note'><b>Moon names.</b> The twelve moon names are those recorded in the Lower "
                 "Tanana Dene Dictionary; several moons have more than one name, shown in the pop-ups. Speakers "
                 "did not all use the same set, and the matching of names to Gregorian months is approximate.</div>"
                 f"<div class='sd-note'><b>Current settings.</b> {esc(lunar.START_RULES[r.start])}; "
                 f"{esc(lunar.CRITERIA[r.crit])}; {esc(lunar.LEAP_RULES[r.leap])}.</div>"))
    st.html(card("Subsistence and cultural notes",
                 "<div class='sd-note'>Each moon's pop-up lists subsistence first: hunting, fishing, trapping, "
                 "gathering, preparing and storing food, and moving camp, from the dictionary's examples and from "
                 "the Moose Creek Bluff monograph. A note is placed in the moon whose month it names; where the "
                 "source gives only a season, the app places it in a moon of that season. The ADF&G table is a "
                 "convenience copy of current regulations, not a substitute for them.</div>"))
    st.html(card("The rock art",
                 "<div class='sd-note'>The red figures are from J. Louis Giddings' 1940 sketches of the "
                 "pictographs at Moose Creek Bluff (Ddheł Edeeniiłeni), reproduced in Gutoski and Smith (eds.) "
                 "2026. Each moon shows one figure. The monograph reads the tally marks of the two sled groups as "
                 "eight cold and four warm lunar months, so the four-mark summer sled is placed on a warm moon and "
                 "the eight-mark winter sled on a cold one; the rest of the pairing is decoration.</div>"
                 f"<div class='sd-src'>{esc(rockart.CREDIT)}</div>"))
    st.html(card("Sources", "<ul>"
                 "<li>James Kari (compiler and editor), <i>Lower Tanana Dene Dictionary</i>. Alaska Native Language "
                 "Center, University of Alaska Fairbanks, 2024.</li>"
                 "<li>Martin Gutoski and Gerad Smith (eds.), <i>The Transformers' Rock Art Panels at Moose Creek "
                 "Bluff</i>. Anthropological Papers of the University of Alaska, 2026.</li>"
                 "<li>Christopher M. Cannon, <i>Northern Dene Astronomical and Sky-Related Knowledge: A Comparative "
                 "Anthropological Study</i>. PhD dissertation, University of Alaska Fairbanks, 2021.</li>"
                 "<li>The Orthodox Church in America (oca.org) for the saints of Alaska; Sky Paschalion for the "
                 "Byzantine feasts, fasts and saints, computed here on the Julian calendar of the Diocese of "
                 "Alaska.</li>"
                 "<li><i>The Book of Common Prayer</i> (1979) and <i>Lesser Feasts and Fasts 2024</i>, The "
                 "Episcopal Church (Church Publishing / DFMS).</li>"
                 "<li>Alaska Department of Fish and Game regulation booklets, news releases and emergency orders "
                 "(sources listed row by row).</li>"
                 "<li>NASA JPL DE440s ephemeris via Skyfield; GeoNames place data via geonamescache.</li></ul>"))
