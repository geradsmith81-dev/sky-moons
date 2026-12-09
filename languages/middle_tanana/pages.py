# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The pages of Sky Unenh. Each render_* function takes the context dict built in app.py."""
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
import episcopal_notes as en
import orthodox as ox
from . import lore
from . import words as mw
from . import lunar
from . import popups as pp
import plant_seasons as ps
import rockart
import sky_engine as se
from . import subsistence as sb
from . import theme
from . import wheel
from sharedcore.ui import month_box
from .theme import card, mt

esc = pp.esc
DAY_HEADS = [w["mt"] for w in mw.WEEKDAYS]
# The statement for the Church year page is shared by the Tanana languages (core/church_history.py).
CHURCH_STATEMENT = church_history.TANANA_STATEMENT
CHURCH_WORD = "neeghe dedeniiy yex"        # 'church', MT lexicon l. 15777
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
    return f"{m.pos}. {m.info['mt']} ({m.info['short']}) · {m.start:%d %b} – {m.end:%d %b %Y}"


def _illum(d: date, tz: str) -> tuple[float, bool]:
    noon = datetime.combine(d, time(12), ZoneInfo(tz)).astimezone(timezone.utc)
    f = float(se.moon_illumination([noon])[0])
    el = float(se.moon_elongation([noon])[0])
    return f, el < 180


def _phase_key(f: float, waxing: bool) -> str:
    if f < 0.03:
        return "new"
    if f > 0.97:
        return "full"
    if 0.4 <= f <= 0.6:
        return "half" if waxing else "last_half"
    if f < 0.5:
        return "waxing" if waxing else "waning_crescent"
    return "waxing_gibbous" if waxing else "waning_gibbous"


PHASE_ENGLISH = {"new": "new moon (no moon seen)", "full": "full moon", "half": "first quarter (half moon)",
                 "last_half": "last quarter (half moon)", "waxing": "waxing crescent",
                 "waning_crescent": "waning crescent", "waxing_gibbous": "waxing gibbous",
                 "waning_gibbous": "waning gibbous"}


def _phase_word(f: float, waxing: bool) -> str:
    return PHASE_ENGLISH[_phase_key(f, waxing)]


def _phase_html(f: float, waxing: bool) -> str:
    """The English phase name with its Middle Tanana form and, where the form is not attested, a flag."""
    w = mw.MOON_WORDS[_phase_key(f, waxing)]
    return f"{esc(_phase_word(f, waxing))} ({mt(w['mt'])}{pp.flag(w)})"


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


def _major_church_lines(ctx, d: date, right: bool = False) -> list[str]:
    """For the Moon page: only Principal Feasts, Feasts of our Lord, Major Feasts and fasts (Episcopal), and
    Pascha, the Great Feasts and the fasts (Alaska Orthodox). Everything else is on the Church year page."""
    out = []
    if ctx.get("church"):
        for name, rank in ep.day(d).feasts:
            out.append(f"<span class='sd-tag feast'>{esc(RANK_LABEL.get(rank, rank))}</span>"
                       f"{pp.church_name(name, right)}")
    if ctx.get("orthodox"):
        for it in ox.major(d):
            out.append(f"<span class='sd-tag orth'>Orthodox</span>{pp.orthodox_name(it, right)}")
    return out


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
    rows += ps.moon_html(mw.moon(key)["greg"], sb.PLANT_SEASONS)
    return rows + (f"<div class='sd-muted' style='margin-top:.4rem'>{pp.pop('The yearly round', pp.round_body())}"
                   f" · Notes placed by month name or season; quotations are the sources' own words.</div>")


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
    moon_pop = pp.moon(m.key, f"{mt(info['mt'], 'sd-lt')}")
    nxt = m.end + timedelta(days=1)
    leap = (" · a leap year (13 moons)" if m.leap_year else " · a common year (12 moons)")
    sighting = ""
    if ctx["rules"].start == "crescent":
        sighting = (f"Day 1 followed the first predicted sighting of the crescent on the evening of {m.seen:%d %B}."
                    if m.seen else "No evening passed the crescent test, so this moon began when the moon before it "
                    "reached 30 days.")
    sky = pp.pop(mt(mw.MOON_WORDS["moon"]["mt"]), pp.sky_body())
    no_moon = pp.pop(mt(mw.MOON_WORDS["new"]["mt"]), pp.no_moon_body())
    darkline = (f"<div class='sd-note'>{no_moon}: a day with no moon, between moons.</div>" if dark else "")
    wd_pop = pp.weekday(wd["n"], label_html=f"Day {wd['n']}")
    top = (f"<div class='sd-big'>Day {m.day(d)} of {moon_pop}</div>"
           f"<div class='sd-note'>{esc(info['greg'])} · '{esc(info['short'])}' · moon {m.pos} of the year "
           f"{lunar.label(m.year)}{leap}</div>"
           f"<div class='sd-note'><b>{wd_pop}</b> · "
           f"{mt(wd['mt'])}{pp.flag(wd)} · {esc(wd['eng'])}, {d:%d %B %Y}</div>"
           f"<div class='sd-note'>{sky}: {_phase_html(f, waxing)}, {f * 100:.0f}% lit. "
           f"{esc(sighting)} The next moon begins {nxt:%A %d %B}.</div>{darkline}"
           f"<div class='sd-muted'>{esc(_sun(ctx, d))}</div>")
    c1, c2 = st.columns([1.35, 1]) if not device.phone() else (st.container(), st.container())
    with c1:
        st.html(card(f"Today · {mt(mw.SUN_WORDS['today']['mt'])}", top))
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
        if ctx.get("church") or ctx.get("orthodox"):
            # Same rule as the Moon page: only the principal and major feasts and the fasts. The rest is on the
            # Church year page.
            lines = _major_church_lines(ctx, d, right=True)
            fast = ox.day(d).fast if ctx.get("orthodox") else None
            if fast and not any(it.key == fast.key for it in ox.major(d)):
                lines.append(f"<i><span class='sd-tag orth'>Orthodox</span>{pp.orthodox_name(fast, right=True)} "
                             f"(until {fast.end:%d %b})</i>")
            body = "".join(f"<div class='sd-note'>{x}</div>" for x in lines) or \
                "<div class='sd-muted'>No principal or major feast or fast today.</div>"
            body += "<div class='sd-src'>Sundays, saints' days and seasons: see the Church year page.</div>"
            st.html(card(f"The church year · {pp.pop(mt(CHURCH_WORD), pp.church_words_body(), right=True)}", body))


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
            f"{pp.moon(m.key, mt(info['mt'], 'sd-lt'))}</div><div class='sd-muted'>{esc(info['greg'])} · "
            f"'{esc(info['short'])}' · {m.length} days · {m.start:%d %b} – {m.end:%d %b %Y} · "
            f"moon {m.pos} of {lunar.label(m.year)}</div></div></div>")

    def cell_lines(d: date) -> str:
        out = []
        for x in _major_church_lines(ctx, d, right=d.isoweekday() % 7 > 3):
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
        heads = "".join(f"<th>{pp.weekday(n, right=n > 4)}{mt(DAY_HEADS[n - 1])}</th>" for n in range(1, 8))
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
               "Church days shown here are the Episcopal Principal Feasts, Feasts of our Lord, Major Feasts and "
               "fasts, and the Alaska Orthodox Pascha, Great Feasts and fasts; Sundays, saints' days and seasons "
               "are on the Church year page. Click an underlined name for notes.")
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
        st.html(wheel.img(moons, today, f, waxing, uid=f"y{y}"))
        st.caption(f"{lunar.label(y)}: {'a year of 13 moons' if moons[0].leap_year else 'a common year of 12 moons'}, "
                   f"from {moons[0].start:%d %B %Y} to {moons[-1].end:%d %B %Y}.")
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
    y = cur.year if cur else lunar.year_of(today)
    rule = ctx["rules"].leap
    leap_moon = f"{mt(mw.LEAP['mt'])} '{esc(mw.LEAP['lit'])}'"
    first = mt(mw.moon(mw.COMMON_ORDER[0])["mt"])
    if rule == "solstice":
        how = ("Twelve moons fall about 11 days short of the solar year. Sky Unenh keeps the moons with their "
               f"seasons by the winter solstice: {mt(mw.moon(mw.SOLSTICE_KEY)['mt'])} is always the moon that holds "
               "the December solstice. When thirteen new moons separate one such moon from the next, the year that "
               f"ends between them has thirteen moons, and the extra moon, {leap_moon}, follows {first} in the fall. "
               "The lexicon records ninchuun naaghe' as the intercalary moon (MT lexicon l. 3772); the placement "
               "after the first moon is this app's choice.")
    else:
        how = ("Twelve moons fall about 11 days short of the solar year. Under the rule chosen in the settings, "
               "Sky Unenh follows the Hebrew calendar: seven years in every 19 (years 3, 6, 8, 11, 14, 17 and 19) "
               f"have thirteen moons" + (" (or, with the spring rule, whenever the March moon would come too early)"
                                         if rule == "spring" else "") +
               f", and the extra moon, {leap_moon}, follows {first} in the fall.")
    lore_notes = "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>"
                         for t, s in lore.SOLSTICE)
    st.html(card("Years of twelve and thirteen moons", f"<div class='sd-note'>{how}</div>" + lore_notes))
    start = y - 9
    rows, circles = [], []
    for yy in range(start, start + 19):
        moons = _block(ctx, yy).year(yy) if yy not in ctx["block"].years() else ctx["block"].year(yy)
        n = len(moons)
        now = " now" if yy == y else ""
        circles.append(f"<span class='sd-cycle {'leap' if n == 13 else 'common'}{now}' "
                       f"title='{lunar.label(yy)}'>{yy % 100:02d}</span>")
        rows.append(f"<tr{' class=sd-cur' if yy == y else ''}><td>{lunar.label(yy)}</td>"
                    f"<td>{n} moons</td><td>{moons[0].start:%d %b %Y} – {moons[-1].end:%d %b %Y}</td>"
                    f"<td class='sd-muted'>{lunar.cycle_year(yy)}</td></tr>")
    st.html("<div>" + "".join(circles) + f"</div><div class='sd-muted'>{lunar.label(start)} to "
            f"{lunar.label(start + 18)}. Red: years of 13 moons. Ringed: this year ({lunar.label(y)}). Each circle "
            "shows the last two digits of the year in which the moon-year ends.</div>")
    st.html("<table class='sd-table'><tr><th>Year</th><th>Moons</th><th>Dates</th><th>Hebrew cycle year</th></tr>"
            f"{''.join(rows)}</table>")
    st.caption("The Hebrew cycle year is shown for comparison with Sky Dodetili and the Hebrew calendar.")


# ------------------------------------------------------------------------------------------------ Church year
def render_church(ctx):
    today = ctx["today"]
    cur = _moon_at(ctx, today)
    years = list(range(lunar.FIRST_YEAR, lunar.LAST_YEAR + 1))
    y = st.selectbox("Year", years, index=years.index(cur.year if cur else today.year), key="ch_year",
                     format_func=lunar.label)
    blk = ctx["block"] if y in ctx["block"].years() else _block(ctx, y)
    moons = blk.year(y)
    st.html(card("Why these church calendars", f"<div class='sd-note'>{esc(CHURCH_STATEMENT)}</div>"))
    cal = st.radio("Church calendar", CHURCH_CALENDARS, horizontal=True, key="ch_calendar")
    if cal == CHURCH_CALENDARS[2]:
        catholic_page.render_year(today, moons, pp=pp, card=card, language="Middle Tanana",
                                  title_word_html=pp.pop(mt(CHURCH_WORD), pp.church_words_body()), us_toggle=True)
    elif cal == CHURCH_CALENDARS[1]:
        _render_orthodox_year(today, moons)
    else:
        _render_episcopal_year(today, moons)


CHURCH_CALENDARS = ("Episcopal (Anglican)", "Alaska Orthodox", "Roman Catholic")


def _history(title: str, notes) -> None:
    with st.expander(title):
        st.html("".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>"
                        for t, s in notes))


def _fish_words_card() -> str:
    rows = "".join(f"<tr><td>{mt(w['mt'])}</td><td>{esc(w['gloss'])}</td><td class='sd-muted'>{esc(mw.ref(w))}</td>"
                   f"<td class='sd-muted'>Mishler 1986: {esc(w['mishler'])}</td></tr>" for w in mw.FISH_WORDS.values())
    return card("Fishing, food and house words",
                "<div class='sd-note'>Words for the fish traps, the fermented-fish cache and the houses of the "
                "Goodpaster and Big Delta band, as the Middle Tanana lexicon writes them, with Craig Mishler's "
                "spelling from Abraham Luke (Born With the River, 1986).</div>"
                f"<table class='sd-table'>{rows}</table>")


def _plants_card() -> str:
    notes = "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>{ps.line(est)}"
                    for (t, s), est in zip(sb.PLANTS, sb.PLANT_SEASONS))
    rows = "".join(f"<tr><td>{mt(w['mt'])}</td><td>{esc(w['gloss'])}</td><td class='sd-muted'>{esc(mw.ref(w))}</td></tr>"
                   for w in mw.PLANT_WORDS)
    return card("Plants and other materials through the year",
                "<div class='sd-note'>Plants, medicines and materials used at many times of the year. Notes tied to "
                "a season are in the moons below.</div>" + notes + f"<div class='sd-muted'>{esc(ps.NOTE)}</div>" +
                f"<h4>Plant and material words</h4><table class='sd-table'>{rows}</table>")


def _render_episcopal_year(today, moons):
    st.html(card(f"The Episcopal Church year in the moons · {pp.pop(mt(CHURCH_WORD), pp.church_words_body())}",
                 "<div class='sd-note'>Principal Feasts, Feasts of our Lord, other Major Feasts and the fasts of the "
                 "Book of Common Prayer (1979), with the commemorations of Lesser Feasts and Fasts 2024, placed in "
                 "the Middle Tanana moons. Easter is the first Sunday after the ecclesiastical full moon on or after "
                 "21 March. Colors are the customary ones and vary between parishes.</div>"
                 "<div class='sd-note'>Click a feast, fast, saint's day, Sunday or season for a short summary. "
                 "The seasons of this year: " + ", ".join(pp.church_name(x) for x in en.SEASONS) + ".</div>"))
    _history("The Episcopal Church in the Tanana Valley", lore.CHURCH_HISTORY)
    alaska_saints.render("episcopal", pp, card)
    church_history.missions_panel("episcopal")
    show_lesser = st.toggle("Show the lesser feasts (commemorations)", value=False, key="ch_lesser")
    for mm in moons:
        rows = []
        for i in range(mm.length):
            d = mm.start + timedelta(days=i)
            day = ep.day(d)
            names = [f"<span class='sd-tag feast'>{esc(RANK_LABEL.get(r, r))}</span>{pp.church_name(n)}"
                     for n, r in day.feasts]
            if day.sunday and not any(day.sunday == n for n, _ in day.feasts):
                names.append(pp.church_name(day.sunday))
            if show_lesser:
                names += [pp.church_name(n) + (" (trial use)" if t else "") for n, t in day.lesser]
            if names:
                rows.append(f"<tr{' class=sd-cur' if d == today else ''}><td>{mm.day(d)}</td>"
                            f"<td>{d:%a %d %b}</td><td>{'<br>'.join(names)}</td></tr>")
        st.html(f"<h4>{mm.pos}. {pp.moon(mm.key)} <span class='sd-muted'>{mm.start:%d %b} – {mm.end:%d %b}</span></h4>"
                f"<table class='sd-table'><tr><th>Day</th><th>Date</th><th>Episcopal</th></tr>{''.join(rows)}</table>")
    st.caption("Names and dates: The Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024 (The Episcopal "
               "Church). The summaries are short notes written for this app from those books; see the books for "
               "the collects, readings and full biographies.")


def _render_orthodox_year(today, moons):
    st.html(card("The Alaska Orthodox year in the moons",
                 "<div class='sd-note'>All the holy days in this app's Orthodox calendar: Pascha, the Twelve Great "
                 "Feasts and the other feasts, the four fasts and the fast days, and the saints' days kept by the "
                 "Orthodox Church in America, among them the Alaskan and North American saints (St. Herman, "
                 "St. Innocent, St. Jacob Netsvetov, St. Juvenaly and St. Peter the Aleut, the Synaxis of All Saints "
                 "of Alaska, St. Olga of Kwethluk, St. Tikhon and others). The Diocese of Sitka and Alaska keeps the "
                 "Julian (Old) calendar, so a fixed feast falls 13 days after its date in the church books: the "
                 "Nativity of Christ, 25 December in the Julian calendar, is 7 January. Pascha follows the Orthodox "
                 "rule. The Julian date of each day is given beside the civil date.</div>"
                 "<div class='sd-note'>Click a name for a short summary. A fast is listed on its first day, "
                 "with the day it ends.</div>"
                 f"<div class='sd-src'>{esc(ox.CREDIT)}</div>"))
    _history("The Orthodox Church among the Goodpaster people", lore.ORTHODOX_HISTORY)
    alaska_saints.render("orthodox", pp, card)
    church_history.missions_panel("orthodox")
    for mm in moons:
        rows = []
        for i in range(mm.length):
            d = mm.start + timedelta(days=i)
            od = ox.day(d)
            names = []
            for it in od.items:
                until = (f" <span class='sd-muted'>(until {it.end:%d %b})</span>"
                         if it.kind == "fast" and it.end and it.end != d else "")
                names.append(f"<span class='sd-tag orth'>{esc(ox.RANK_LABEL.get(it.rank, ''))}</span>"
                             f"{pp.orthodox_name(it, right=True)}{until}")
            if names:
                rows.append(f"<tr{' class=sd-cur' if d == today else ''}><td>{mm.day(d)}</td>"
                            f"<td>{d:%a %d %b}</td><td class='sd-muted'>{esc(ox.julian_label(d))}</td>"
                            f"<td>{'<br>'.join(names)}</td></tr>")
        st.html(f"<h4>{mm.pos}. {pp.moon(mm.key)} <span class='sd-muted'>{mm.start:%d %b} – {mm.end:%d %b}</span></h4>"
                "<table class='sd-table'><tr><th>Day</th><th>Date</th><th>Julian date</th><th>Alaska Orthodox</th>"
                f"</tr>{''.join(rows)}</table>")
    st.caption("Alaska Orthodox dates and summaries: Sky Paschalion and the Orthodox Church in America "
               "(oca.org); Julian (Old) calendar. The summaries are short notes written for this app; see the "
               "church's own calendar and lives of the saints for the services and full lives.")


# ------------------------------------------------------------------------------------------------ Harvest & ADF&G
def render_harvest(ctx):
    st.html(card("The yearly round", "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span>"
                                             f"</div>" for t, s in sb.ROUND)))
    tabs = st.tabs(["Subsistence by moon", "ADF&G seasons"])
    with tabs[0]:
        st.html(_plants_card())
        st.html(_fish_words_card())
        for key in mw.LEAP_ORDER:
            mm = mw.moon(key)
            st.html(card(f"{rockart.img(mm['motif'], 34)} {pp.moon(key)} · {esc(mm['greg'])}",
                         _subsistence_list(key)))
    with tabs[1]:
        if not adfg.rows():
            st.info("The ADF&G table is not included in this copy.")
            return
        a = ctx.get("adfg") or {"cats": None, "groups": None, "residency": None}
        sel = adfg.select(a["cats"], a["groups"], a["residency"], a.get("area_groups"))
        st.html(f"<div class='sd-src'>{esc(adfg.CAVEAT)} {esc(a.get("gap", ""))}</div>")
        st.html(_adfg_table([r for r in sel if not r.expired], folded=False))
        old = [r for r in sel if r.expired]
        if old:
            with st.expander(f"2026 actions that have ended ({len(old)})"):
                st.html(_adfg_table(old))
        st.caption("Regulatory year 1 July 2026 to 30 June 2027 (sport fishing: calendar year 2026). Compiled "
                   "8 December 2026; open questions and emergency orders are listed in docs/ADFG_SOURCES.md.")


# ------------------------------------------------------------------------------------------------ Reading MT
def _word_rows(words) -> str:
    return "".join(f"<tr><td>{mt(w['mt'])}{pp.flag(w)}</td><td>{esc(w['gloss'])}"
                   + (f" (lit. '{esc(w['lit'])}')" if w.get("lit") else "")
                   + f"</td><td class='sd-muted'>{esc(mw.ref(w))}</td></tr>" for w in words)


def render_reading(ctx):
    st.html(card("Reading Middle Tanana",
                 "<div class='sd-note'>Middle Tanana (Dene, ISO 639-3 taa, shared with Lower Tanana) was spoken "
                 "on the Tanana River from Salcha to the Goodpaster River and Healy Lake. The words in this app are "
                 "written as James Kari's Middle Tanana lexicon writes them. A few letters differ from English: "
                 "<b>ł</b> is a voiceless l (air past the sides of the tongue); <b>'</b> is a glottal stop, a catch "
                 "in the throat, and after a consonant (t', ts', ch') it marks an ejective, a popped sound; "
                 "<b>x</b> is the rough sound of German ach, and <b>gh</b> its voiced partner; doubled vowels are "
                 "long; doubled consonants such as <b>ddh</b> and <b>tth</b> are single sounds made with the tongue "
                 "between the teeth; a hook under a vowel (ą, ę, į, ų) marks a nasal vowel.</div>"
                 "<div class='sd-note'>The sound notes below are short summaries in this app's own words, made "
                 "after the Lower Tanana notes in Sky Dodetili; they should be checked against Kari's own "
                 "description of Middle Tanana sounds.</div>"))
    cells = "".join(f"<div><span class='sd-letter' lang='taa'>{esc(a)}</span>{mt(ex)} '{esc(g)}'<br>"
                    f"<span class='sd-muted'>{esc(n)} · l. {ln}</span></div>" for a, ex, g, ln, n in mw.ALPHABET)
    st.html(f"<div class='sd-alpha'>{cells}</div>")
    st.html(card("How the words are marked",
                 "<div class='sd-note'><b>Attested</b> forms are written in the lexicon; the line of the lexicon "
                 "file is given (for example 'MT lexicon l. 3765; MBn, JGn'), with the codes of the speakers or "
                 "sources the lexicon names.</div>"
                 "<div class='sd-note'><b>Composed</b> forms (flag 'composed: check') are phrases this app has "
                 "put together from attested words, such as 'moon' with an attested verb form. Each word is "
                 "attested; the phrase is not.</div>"
                 "<div class='sd-note'><b>Derived</b> forms (flag 'derived: check') are words the lexicon lacks, "
                 "built from attested Middle Tanana roots by the word-formation patterns of the Lower Tanana Dene "
                 "Dictionary (Kari 2024). They are proposals for speakers and linguists to check, not Middle "
                 "Tanana words.</div>"))
    vocab = [("Moons", [dict(mw.moon(k), gloss=f"{mw.moon(k)['greg']}: {mw.moon(k)['short']}", lit=None)
                        for k in mw.LEAP_ORDER]),
             ("Days", [dict(w, gloss=f"Day {w['n']}, {w['eng']}: {w['gloss']}") for w in mw.WEEKDAYS]),
             ("The moon and sun", list(mw.MOON_WORDS.values()) + list(mw.SUN_WORDS.values())),
             ("Seasons", list(mw.SEASONS.values())),
             ("Fishing, food and houses", list(mw.FISH_WORDS.values())),
             ("Plants and materials", mw.PLANT_WORDS)]
    for title, rows in vocab:
        st.html(f"<h4>{esc(title)}</h4><table class='sd-table'>{_word_rows(rows)}</table>")
    review = [w for w in mw.all_words() if w.get("status", "attested") != "attested"]
    rows = "".join(f"<tr><td>{mt(w['mt'])}{pp.flag(w)}</td><td>{esc(w['gloss'])}</td><td class='sd-muted'>"
                   + esc("; ".join(f"{a} (l. {b})" for a, b in mw.PARTS.get(w["mt"], [])))
                   + (f"<br>{esc(w['how'])}" if w.get("how") else "") + "</td></tr>" for w in review)
    st.html(card("Forms to check with speakers",
                 f"<table class='sd-table'><tr><th>Form</th><th>Meaning</th><th>Built from</th></tr>{rows}"
                 "</table>"))
    st.caption("Attested forms: Middle Tanana Dene lexicon (Kari, version 2.3), cited by line of the file "
               "MTlexicon-current-july10.lex. Derived forms follow the Lower Tanana Dene Dictionary (Kari 2024).")


# ------------------------------------------------------------------------------------------------ About
def render_about(ctx):
    r = ctx["rules"]
    st.html(card("How Sky Unenh works",
                 "<div class='sd-note'><b>Moons.</b> Each moon begins at the place chosen in the settings. With "
                 "the first-crescent rule (the default) the moon's Day 1 is the day after the evening on which the "
                 "young crescent is first predicted visible (Yallop's test, NASA JPL DE440s ephemeris). In the far "
                 "north the young moon often sets before the sun in late summer and autumn; when no evening "
                 "passes the test, the moon is given 30 days. With the dark-moon rule, Day 1 is the day after the "
                 "astronomical new moon. A moon always has 29 or 30 days.</div>"
                 "<div class='sd-note'><b>Years.</b> The Salcha year began in September (Andrews 1975, p. 69), so "
                 f"the year begins with {mt(mw.moon('s01')['mt'])} 'bull moose rutting time' and is named by the "
                 "Gregorian years it spans (for example 2026–27). With the solstice rule (the default), "
                 f"{mt(mw.moon(mw.SOLSTICE_KEY)['mt'])} always holds the December solstice; a year that needs a "
                 f"thirteenth moon adds {mt(mw.LEAP['mt'])} 'bull moose's eye', which the lexicon records as the "
                 "intercalary moon, after the first moon. The settings also offer the Hebrew 19-year cycle and "
                 "its spring rule, as in Sky Dodetili.</div>"
                 "<div class='sd-note'><b>Weeks.</b> Days are numbered Day 1 (Sunday) to Day 7 (Saturday). The "
                 "lexicon records only the Saturday name; the others are derived from Lower Tanana patterns and "
                 "flagged.</div>"
                 "<div class='sd-note'><b>Moon names.</b> The twelve moon names are those recorded in the Middle "
                 "Tanana lexicon, chiefly from Mertie Baggen's and Janice Gould's notes; several moons have more "
                 "than one name, shown in the pop-ups. Speakers did not all use the same set, and the matching of "
                 "names to Gregorian months is approximate.</div>"
                 f"<div class='sd-note'><b>Current settings.</b> {esc(lunar.START_RULES[r.start])}; "
                 f"{esc(lunar.CRITERIA[r.crit])}; {esc(lunar.LEAP_RULES[r.leap])}.</div>"))
    st.html(card("Subsistence and cultural notes",
                 "<div class='sd-note'>Each moon's pop-up lists subsistence first: hunting, fishing, trapping, "
                 "gathering, preparing and storing food, and moving camp, from the lexicon's examples, from "
                 "Andrews' account of the Salcha annual cycle and from The Gift of the Middle Tanana. A note is "
                 "placed in the moon whose month it names; where the source gives only a season, the app places "
                 "it in a moon of that season. Quotations are given only from the lexicon and Smith; Andrews is "
                 "paraphrased because the available copy is an OCR text. The ADF&G table is a convenience copy of "
                 "current regulations, not a substitute for them.</div>"))
    st.html(card("The Episcopal Church year",
                 "<div class='sd-note'>The Principal Feasts, Feasts of our Lord, other Major Feasts, fasts, "
                 "seasons and the commemorations of Lesser Feasts and Fasts 2024 are placed in the moons. Click "
                 "any of these names for a short summary written for this app from the Book of Common Prayer "
                 "(1979) and Lesser Feasts and Fasts 2024.</div>"))
    st.html(card("The rock art",
                 "<div class='sd-note'>The red figures are from J. Louis Giddings' 1940 sketches of the "
                 "pictographs at Moose Creek Bluff (Ddheł Edeeniileni, MT lexicon l. 14268), reproduced in Gutoski and Smith (eds.) "
                 "2026. Moose Creek Bluff is in Middle Tanana country, and the lexicon records that Yochukh made "
                 "drawings there. Each moon shows one figure. The monograph reads the tally marks of the two sled "
                 "groups as eight cold and four warm lunar months, so the four-mark summer sled is placed on a "
                 "warm moon and the eight-mark winter sled on a cold one; the rest of the pairing is "
                 "decoration.</div>"
                 f"<div class='sd-src'>{esc(rockart.CREDIT)}</div>"))
    st.html(card("Sources", "<ul>"
                 "<li>James Kari (compiler), Middle Tanana Dene lexicon, Toolbox file MTlexicon-current-july10.lex, "
                 "version 2.3 (2019).</li>"
                 "<li>James Kari (compiler and editor), <i>Lower Tanana Dene Dictionary</i>. Alaska Native Language "
                 "Center, University of Alaska Fairbanks, 2024 (word-formation patterns for the derived forms).</li>"
                 "<li>Elizabeth F. Andrews, <i>Salcha: An Athapaskan Band of the Tanana River and Its Culture</i>. "
                 "M.A. thesis, University of Alaska, 1975.</li>"
                 "<li>Gerad M. Smith, <i>The Gift of the Middle Tanana: Dene Pre-Colonial History in the Alaskan "
                 "Interior</i>. Lexington Books, 2022.</li>"
                 "<li>Martin Gutoski and Gerad Smith (eds.), <i>The Transformers' Rock Art Panels at Moose Creek "
                 "Bluff</i>. Anthropological Papers of the University of Alaska, 2026.</li>"
                 "<li><i>The Book of Common Prayer</i> (1979) and <i>Lesser Feasts and Fasts 2024</i>, The "
                 "Episcopal Church (Church Publishing / DFMS).</li>"
                 "<li>Alaska Department of Fish and Game regulation booklets, news releases and emergency orders "
                 "(sources listed row by row).</li>"
                 "<li>NASA JPL DE440s ephemeris via Skyfield; GeoNames place data via geonamescache.</li></ul>"))
