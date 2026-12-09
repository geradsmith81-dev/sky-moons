# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The pages of Sky Dołt'ol. Each render_* function takes the context dict built in app.py."""
from __future__ import annotations

import html
import re
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

import streamlit as st

import adfg
import church_history
import catholic as ca
import alaska_saints
import catholic_page
import device
import episcopal as ep
import episcopal_notes as en
import orthodox as ox
from . import lore
from . import words as tw
from . import lunar
from . import popups as pp
import plant_seasons as ps
import rockart
import sky_engine as se
from . import subsistence as sb
from . import theme
from . import wheel
from sharedcore.ui import month_box
from .theme import card, tn

esc = pp.esc
DAY_HEADS = [w["ut"] for w in tw.WEEKDAYS]
# For the Church year page (core/church_history.py, from Loyens 1966 and Williams 2009).
CHURCH_STATEMENT = church_history.KOYUKON_STATEMENT
CHURCH_LABEL = "Dzaanh hʉkʉh, the feast days"   # KAD p. 164 'holiday, feast day, lit. big day'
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
    return f"{m.pos}. {m.info['ut']} ({m.info['short']}) · {m.start:%d %b} – {m.end:%d %b %Y}"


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
    """The English phase name with its Koyukon form, where there is one, and a flag if the form is not attested."""
    w = tw.MOON_WORDS[_phase_key(f, waxing)]
    if not w["ut"]:
        return esc(_phase_word(f, waxing))
    return f"{esc(_phase_word(f, waxing))} ({tn(w['ut'])}{pp.flag(w)})"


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
    """For the Moon page: only Easter, the solemnities, the Triduum, Ash Wednesday and Nulato's patronal feast
    (Roman Catholic), the Principal Feasts, Feasts of our Lord, Major Feasts and fasts (Episcopal), and Pascha,
    the Great Feasts and the fasts (Alaska Orthodox). Everything else is on the Church year page."""
    out = []
    if ctx.get("catholic"):
        for it in ca.major(d):
            out.append(f"<span class='sd-tag cath'>{esc(ca.RANK_LABEL.get(it.rank, ''))}</span>"
                       f"{pp.catholic_name(it, right)}")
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
    rows += ps.moon_html(tw.moon(key)["greg"], sb.PLANT_SEASONS)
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
    moon_pop = pp.moon(m.key, f"{tn(info['ut'], 'sd-lt')}")
    nxt = m.end + timedelta(days=1)
    leap = (" · a leap year (13 moons)" if m.leap_year else " · a common year (12 moons)")
    sighting = ""
    if ctx["rules"].start == "crescent":
        sighting = (f"Day 1 followed the first predicted sighting of the crescent on the evening of {m.seen:%d %B}."
                    if m.seen else "No evening passed the crescent test, so this moon began when the moon before it "
                    "reached 30 days.")
    sky = pp.pop(tn(tw.MOON_WORDS["moon"]["ut"]), pp.sky_body())
    no_moon = pp.pop("no moon", pp.no_moon_body())
    darkline = (f"<div class='sd-note'>{no_moon}: a day with no moon, between moons.</div>" if dark else "")
    wd_pop = pp.weekday(wd["n"], label_html=f"Day {wd['n']}")
    top = (f"<div class='sd-big'>Day {m.day(d)} of {moon_pop}</div>"
           f"<div class='sd-note'>{esc(info['greg'])} · '{esc(info['short'])}' · moon {m.pos} of the year "
           f"{lunar.label(m.year)}{leap}</div>"
           f"<div class='sd-note'><b>{wd_pop}</b> · "
           f"{tn(wd['ut'])}{pp.flag(wd)} · {esc(wd['eng'])}, {d:%d %B %Y}</div>"
           f"<div class='sd-note'>{sky}: {_phase_html(f, waxing)}, {f * 100:.0f}% lit. "
           f"{esc(sighting)} The next moon begins {nxt:%A %d %B}.</div>{darkline}"
           f"<div class='sd-muted'>{esc(_sun(ctx, d))}</div>")
    c1, c2 = st.columns([1.35, 1]) if not device.phone() else (st.container(), st.container())
    with c1:
        st.html(card(f"Today · {tn(tw.SUN_WORDS['today']['ut'])}", top))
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
        if ctx.get("church") or ctx.get("orthodox") or ctx.get("catholic"):
            # Same rule as the Moon page: only the principal and major feasts and the fasts. The rest is on the
            # Church year page.
            lines = _major_church_lines(ctx, d, right=True)
            fast = ox.day(d).fast if ctx.get("orthodox") else None
            if fast and not any(it.key == fast.key for it in ox.major(d)):
                lines.append(f"<i><span class='sd-tag orth'>Orthodox</span>{pp.orthodox_name(fast, right=True)} "
                             f"(until {fast.end:%d %b})</i>")
            body = "".join(f"<div class='sd-note'>{x}</div>" for x in lines) or \
                "<div class='sd-muted'>No principal or major feast or fast today.</div>"
            if ctx.get("catholic"):
                cd_ = ca.day(d)
                bits = [esc(cd_.season_label)] + ([pp.catholic_name(it, right=True) for it in cd_.items
                                                   if it.kept and it.rank not in ca.MAJOR_RANKS]
                                                  or ([esc(cd_.sunday)] if cd_.sunday else []))
                body += (f"<div class='sd-note'><span class='sd-tag cath'>Catholic</span>"
                         f"<span class='sd-swatch' style='background:{ca.COLOURS[cd_.colour]}'></span> "
                         f"{' · '.join(b for b in bits if b)}</div>")
            body += "<div class='sd-src'>Sundays, saints' days and seasons: see the Church year page.</div>"
            st.html(card(f"The church year · {pp.pop(esc(CHURCH_LABEL), pp.church_words_body(), right=True)}", body))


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
            f"{pp.moon(m.key, tn(info['ut'], 'sd-lt'))}</div><div class='sd-muted'>{esc(info['greg'])} · "
            f"'{esc(info['short'])}'{' · embolismal' if info.get('emb') else ''} · {m.length} days · {m.start:%d %b} – {m.end:%d %b %Y} · "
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
        heads = "".join(f"<th>{pp.weekday(n, right=n > 4)}{tn(DAY_HEADS[n - 1])}</th>" for n in range(1, 8))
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
               "Church days shown here are the Roman Catholic Easter, solemnities, Triduum, Ash Wednesday and "
               "Nulato's patronal feast, and, if turned on in the settings, the Episcopal Principal Feasts, Feasts "
               "of our Lord, Major Feasts and fasts and the Alaska Orthodox Pascha, Great Feasts and fasts; "
               "Sundays, saints' days and seasons are on the Church year page. Click an underlined name for "
               "notes.")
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
    first = tn(tw.moon(tw.SOLSTICE_KEY)["ut"])
    embs = ", ".join(f"{pp.moon(k)} ({esc(tw.moon(k)['greg'])})" for k in tw.EMBOLISMAL)
    how = ("<div class='sd-note'>Twelve moons fall about 11 days short of the solar year. Jetté recorded sixteen "
           "Koyukon month names: twelve used every year and four embolismal months, \"one for each season of the "
           "year. Any of these may be inserted when necessary.\" He adds that the position of the extra month \"is not indifferent, but must be such as to preserve their significance to the names of the other months\" (KAD p. 739). They are " + embs + ".</div>"
           f"<div class='sd-note'>Sky Dołt'ol begins every year with {first}, the moon that holds the December "
           "solstice, as Jetté's first month does. When thirteen new moons separate one solstice moon from the next, "
           "the year needs a thirteenth moon. The app then reads the months through in order and, at each "
           "embolismal slot, asks whether the moon that would take the next regular month's name would end too "
           "early for it: Telel Zo'ʉ before about 22 January, the canoe month before about 24 April, Nołdlaagh "
           "Noghe' before about 23 August. The extra month goes in at the first slot where the months are found "
           "running ahead of the sun; if none, the winter one ends the year. Each of the four comes in about a "
           "quarter of leap years. Jetté gives no rule for the choice, so this rule is the app's own proposal.</div>")
    lore_notes = "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s_)})</span></div>"
                         for t, s_ in lore.SOLSTICE)
    st.html(card("Years of twelve and thirteen moons", how + lore_notes))
    start = y - 9
    rows, circles = [], []
    for yy in range(start, start + 19):
        blk = _block(ctx, yy) if yy not in ctx["block"].years() else ctx["block"]
        moons = blk.year(yy)
        n = len(moons)
        emb = next((m.key for m in moons if m.is_leap_moon), None)
        now = " now" if yy == y else ""
        circles.append(f"<span class='sd-cycle {'leap' if n == 13 else 'common'}{now}' "
                       f"title='{lunar.label(yy)}'>{yy % 100:02d}</span>")
        added = (f"{tn(tw.moon(emb)['ut'])} <span class='sd-muted'>({esc(tw.moon(emb)['greg'])})</span>"
                 if emb else "<span class='sd-muted'>none</span>")
        rows.append(f"<tr{' class=sd-cur' if yy == y else ''}><td>{lunar.label(yy)}</td>"
                    f"<td>{n} moons</td><td>{moons[0].start:%d %b %Y} – {moons[-1].end:%d %b %Y}</td>"
                    f"<td>{added}</td></tr>")
    st.html("<div>" + "".join(circles) + f"</div><div class='sd-muted'>{lunar.label(start)} to "
            f"{lunar.label(start + 18)}. Red: years of 13 moons. Ringed: this year ({lunar.label(y)}). Each circle "
            "shows the last two digits of the year in which the moon-year ends.</div>")
    st.html("<table class='sd-table'><tr><th>Year</th><th>Moons</th><th>Dates</th><th>Embolismal month added</th></tr>"
            f"{''.join(rows)}</table>")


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
        _render_orthodox_year(today, moons)
    elif cal == CHURCH_CALENDARS[1]:
        _render_episcopal_year(today, moons)
    else:
        _render_catholic_year(today, moons)


CHURCH_CALENDARS = ("Roman Catholic", "Episcopal (Anglican)", "Alaska Orthodox")


def _render_catholic_year(today, moons):
    catholic_page.render_year(today, moons, pp=pp, card=card, language="Koyukon",
                              title_word_html=pp.pop(esc(CHURCH_LABEL), pp.church_words_body()),
                              history=lore.CATHOLIC_HISTORY, history_title="The Catholic mission at Nulato",
                              patronal_note="Our Lady of the Snows, 5 August, is Nulato's patronal feast.")


def _history(title: str, notes) -> None:
    with st.expander(title):
        st.html("".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>"
                        for t, s in notes))


def _word_table(words) -> str:
    return "".join(f"<tr><td>{tn(w['ut'])}{pp.flag(w)}</td><td>{esc(w['gloss'])}</td>"
                   f"<td class='sd-muted'>{esc(tw.ref(w))}</td></tr>" for w in words)


def _fish_words_card() -> str:
    uses = "".join(f"<div class='sd-note'>{esc(t)} <span class='sd-src'>({esc(s)})</span></div>{ps.line(est)}"
                   for (t, s), est in zip(sb.PLANT_USES, sb.PLANT_SEASONS))
    return card("Harvest, travel, animal and plant words",
                "<div class='sd-note'>Fish traps, caches, snowshoes and canoes, and the animals and plants of the "
                "subsistence notes, as the Koyukon Athabaskan Dictionary (Jetté and Jones 2000) writes them.</div>"
                f"<table class='sd-table'>{_word_table(tw.HARVEST_WORDS.values())}</table>"
                f"<table class='sd-table'>{_word_table(tw.ANIMAL_WORDS.values())}</table>"
                f"<table class='sd-table'>{_word_table(tw.PLANT_WORDS.values())}</table>"
                "<div class='sd-note'><b>Plants as material</b>:</div>" + uses
                + f"<div class='sd-muted'>{esc(ps.NOTE)}</div>")


def _render_episcopal_year(today, moons):
    st.html(card(f"The Episcopal Church year in the moons · {pp.pop(esc(CHURCH_LABEL), pp.church_words_body())}",
                 "<div class='sd-note'>Principal Feasts, Feasts of our Lord, other Major Feasts and the fasts of the "
                 "Book of Common Prayer (1979), with the commemorations of Lesser Feasts and Fasts 2024, placed in "
                 "the Koyukon moons. Easter is the first Sunday after the ecclesiastical full moon on or after "
                 "21 March. Colors are the customary ones and vary between parishes.</div>"
                 "<div class='sd-note'>Click a feast, fast, saint's day, Sunday or season for a short summary. "
                 "The seasons of this year: " + ", ".join(pp.church_name(x) for x in en.SEASONS) + ".</div>"))
    _history("Episcopal missions on the upper Yukon, in Upper Koyukon country", lore.CHURCH_HISTORY)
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
    _history("Nulato, the Russian post and the Orthodox Church", lore.ORTHODOX_HISTORY)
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
        st.html(_fish_words_card())
        for key in tw.LEAP_ORDER:
            mm = tw.moon(key)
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
                   "8 December 2026 for the Tanana Valley apps; open questions and emergency orders are listed in "
                   "docs/ADFG_SOURCES.md.")


# ------------------------------------------------------------------------------------------------ Reading MT
def _word_rows(words) -> str:
    return "".join(f"<tr><td>{tn(w['ut'])}{pp.flag(w)}</td><td>{esc(w['gloss'])}"
                   + (f" (lit. '{esc(w['lit'])}')" if w.get("lit") else "")
                   + f"</td><td class='sd-muted'>{esc(tw.ref(w))}</td></tr>" for w in words)


def render_reading(ctx):
    st.html(card("Reading Koyukon",
                 "<div class='sd-note'>Koyukon (Denaakk'e, ISO 639-3 koy) is spoken along the middle Yukon and the "
                 "Koyukuk, in three dialects: Lower (L: Kaltag, Nulato), Central (C: Koyukuk, Galena, Ruby, Huslia) "
                 "and Upper (U: Tanana, Stevens Village, Rampart, Allakaket). Every Koyukon word in this app is "
                 "written as Jetté and Jones's <i>Koyukon Athabaskan Dictionary</i> (2000) writes it, read from the "
                 "page images of the printed dictionary. Most entries are Central Koyukon; the dictionary marks "
                 "dialect forms L, C and U. Lower Koyukon has m where Central and Upper have b, so the month "
                 "names begin Menenh in Lower Koyukon and Benenh upriver.</div>"
                 "<div class='sd-note'>A few letters differ from English: <b>ł</b> is a voiceless l (air past the "
                 "sides of the tongue); <b>'</b> is a glottal stop, and after a consonant (t', ts', tl', k') it marks "
                 "an ejective; doubled consonants (kk, gg, tt) are a different series from single ones; <b>gh</b> is "
                 "a voiced sound at the back of the mouth; <b>ʉ</b> (barred u) is a short reduced vowel; doubled "
                 "vowels are long. The sound notes below are short approximations from the dictionary's guide "
                 "(KAD pp. lxvi-lxxi).</div>"))
    cells = "".join(f"<div><span class='sd-letter' lang='koy'>{esc(a)}</span>{tn(ex)} '{esc(g)}'<br>"
                    f"<span class='sd-muted'>{esc(n)} · {esc(pg)}</span></div>" for a, ex, g, pg, n in tw.ALPHABET)
    st.html(f"<div class='sd-alpha'>{cells}</div>")
    st.html(card("How the words are marked",
                 "<div class='sd-note'><b>Attested</b> forms are written in the Koyukon Athabaskan Dictionary; the "
                 "printed page is given ('KAD p. 739'). All sixteen month names and all seven day names are "
                 "attested: they are Jetté's, from Nulato and Kokrines (1898-1927), with the dialect forms and other "
                 "names the dictionary gives.</div>"
                 "<div class='sd-note'><b>Derived</b> forms (flag 'derived: check') use an attested Koyukon word in a "
                 "sense the dictionary does not give, following the word-formation patterns of the Lower Tanana Dene "
                 "Dictionary (Kari 2024). <b>Composed</b> forms (flag 'composed: check') would be phrases put "
                 "together from attested words. They are proposals for speakers and linguists to check.</div>"))
    vocab = [("Moons", [dict(tw.moon(k), gloss=f"{tw.moon(k)['greg']}: '{tw.moon(k)['lit']}'", lit=None)
                        for k in tw.LEAP_ORDER]),
             ("Days", [dict(w, gloss=f"Day {w['n']}, {w['eng']}") for w in tw.WEEKDAYS]),
             ("The moon, sun and day", list({w["ut"]: w for w in tw.MOON_WORDS.values() if w["ut"]}.values())
              + list(tw.SUN_WORDS.values())),
             ("Seasons", list({w["ut"]: w for w in tw.SEASONS.values()}.values()) + list(tw.SEASONS_OTHER.values())),
             ("Church", list(tw.CHURCH_WORDS.values())),
             ("Sky and weather", list(tw.SKY_WORDS.values())),
             ("Harvest and travel", list(tw.HARVEST_WORDS.values())),
             ("Animals", list(tw.ANIMAL_WORDS.values())),
             ("Plants", list(tw.PLANT_WORDS.values())),
             ("Feasts, gatherings and places", list(tw.CULTURE_WORDS.values()))]
    for title, rows in vocab:
        st.html(f"<h4>{esc(title)}</h4><table class='sd-table'>{_word_rows(rows)}</table>")
    review = [w for w in tw.unique_words() if w.get("status", "attested") != "attested"]
    rows = "".join(f"<tr><td>{tn(w['ut'])}{pp.flag(w)}</td><td>{esc(w['gloss'])}</td><td class='sd-muted'>"
                   + esc("; ".join(f"{a} ({b})" for a, b in tw.PARTS.get(w["ut"], [])))
                   + (f"<br>{esc(w['how'])}" if w.get("how") else "") + "</td></tr>" for w in review)
    st.html(card("Forms to check with speakers",
                 f"<table class='sd-table'><tr><th>Form</th><th>Meaning</th><th>Built from</th></tr>{rows}"
                 "</table>"))
    st.caption("Attested forms: Jetté and Jones, Koyukon Athabaskan Dictionary (Alaska Native Language Center, "
               "2000), cited by printed page ('KAD p.'). Derived forms follow the Lower Tanana Dene Dictionary "
               "(Kari 2024).")


# ------------------------------------------------------------------------------------------------ About
def render_about(ctx):
    r = ctx["rules"]
    st.html(card("How Sky Dołt'ol works",
                 "<div class='sd-note'><b>Moons.</b> Each moon begins at the place chosen in the settings. With "
                 "the first-crescent rule (the default) the moon's Day 1 is the day after the evening on which the "
                 "young crescent is first predicted visible (Yallop's test, NASA JPL DE440s ephemeris). In the far "
                 "north the young moon often sets before the sun in late summer and autumn; when no evening "
                 "passes the test, the moon is given 30 days. With the dark-moon rule, Day 1 is the day after the "
                 "astronomical new moon. A moon always has 29 or 30 days.</div>"
                 "<div class='sd-note'><b>Years.</b> The year begins with "
                 f"{tn(tw.moon(tw.SOLSTICE_KEY)['ut'])}, the moon that holds the December solstice: Jetté's first "
                 "month \"includes the winter solstice, and is the first in the cycle\" (KAD p. 470), and hʉyh "
                 "kk'aatl'ot means 'winter solstice, the new year' (KAD p. 276). The year is named by the Gregorian "
                 "years it spans (for example 2026–27). A year of thirteen moons takes one of Jetté's four "
                 "embolismal months, chosen by the season in which the months are found running ahead of the sun "
                 "(see the 12 and 13 moons page). That rule is the app's own.</div>"
                 "<div class='sd-note'><b>Weeks.</b> Days are numbered Day 1 (Sunday) to Day 7 (Saturday), with the "
                 "Koyukon day names from the dictionary.</div>"
                 "<div class='sd-note'><b>Moon names.</b> The sixteen month names are those Fr. Jules Jetté recorded "
                 "at Nulato and Kokrines (1898-1927), in the spelling of the Koyukon Athabaskan Dictionary (Jetté and "
                 "Jones 2000), with the other names and dialect forms it gives. None is made up for this app.</div>"
                 f"<div class='sd-note'><b>Current settings.</b> {esc(lunar.START_RULES[r.start])}; "
                 f"{esc(lunar.CRITERIA[r.crit])}; {esc(lunar.LEAP_RULES[r.leap])}.</div>"))
    st.html(card("Subsistence and cultural notes",
                 "<div class='sd-note'>Each moon's pop-up lists subsistence first: hunting, fishing, trapping, "
                 "gathering, moving camp, and feasts. The notes come from Loyens's study of the Nulato Lower Koyukon "
                 "(1966) and Gudgel-Holmes's account of the Kantishna seasonal cycle (1991), each saying whose round "
                 "it is, and from Jetté's notes in the dictionary. A note is placed in the moon whose month it names; "
                 "where the source gives only a season, the app places it in a moon of that season. Quotations are "
                 "the sources' own words. The ADF&G table is a convenience copy of current regulations for the "
                 "Tanana Valley, and does not cover Units 21 and 24.</div>"))
    st.html(card("The church year",
                 "<div class='sd-note'><b>Roman Catholic</b> (shown by default): the feasts, seasons and saints' days "
                 "of the Latin Church from Sky Paschalion, with the transfers of the General Norms and, by default, "
                 "of the dioceses of the United States; Our Lady of the Snows (5 August) as Nulato's patronal feast "
                 "(Loyens 1966). <b>Episcopal</b>: the Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024. "
                 "<b>Alaska Orthodox</b>: the Julian calendar of the Diocese of Sitka and Alaska, from Sky "
                 "Paschalion. Click any name for a short summary.</div>"))
    st.html(card("The rock art",
                 "<div class='sd-note'>The red figures are from J. Louis Giddings' 1940 sketches of the "
                 "pictographs at Moose Creek Bluff, reproduced in Gutoski and Smith (eds.) 2026. Moose Creek Bluff "
                 "is on the Tanana River, in Lower and Middle Tanana country, not in Koyukon country; the figures are "
                 "used here, as in the sibling apps, as decoration from the Tanana Valley. Each moon shows one "
                 "figure; the pairing is decoration.</div>"
                 f"<div class='sd-src'>{esc(rockart.CREDIT)}</div>"))
    st.html(card("Sources", "<ul>"
                 "<li>Jules Jetté and Eliza Jones, <i>Koyukon Athabaskan Dictionary</i>, ed. James Kari. Alaska Native "
                 "Language Center, 2000. Read from the page images of the printed dictionary.</li>"
                 "<li>William J. Loyens, <i>The Changing Culture of the Nulato Koyukon Indians</i>. PhD dissertation, "
                 "University of Wisconsin, 1966.</li>"
                 "<li>Dianne Gudgel-Holmes (ed.), <i>Native Place Names of the Kantishna Drainage, Alaska</i>. "
                 "National Park Service, 1991.</li>"
                 "<li>James Kari, <i>Lower Tanana Dene Dictionary</i> (Alaska Native Language Center, 2024): "
                 "word-formation patterns for derived forms.</li>"
                 "<li>Chris M. Cannon, <i>Northern Dene Astronomical and Sky-Related Knowledge</i>. PhD dissertation, "
                 "University of Alaska Fairbanks, 2021.</li>"
                 "<li>Martin Gutoski and Gerad Smith (eds.), <i>The Transformers' Rock Art Panels at Moose Creek "
                 "Bluff</i>. Anthropological Papers of the University of Alaska, 2026.</li>"
                 "<li>Sky Paschalion (Gerad Smith): the Latin and Orthodox feasts, saints and summaries.</li>"
                 "<li>General Norms for the Liturgical Year and the Calendar (1969); USCCB, Liturgical Calendar for "
                 "the Dioceses of the United States.</li>"
                 "<li><i>The Book of Common Prayer</i> (1979) and <i>Lesser Feasts and Fasts 2024</i>, The "
                 "Episcopal Church (Church Publishing / DFMS).</li>"
                 "<li>Alaska Department of Fish and Game regulation booklets, news releases and emergency orders "
                 "(sources listed row by row).</li>"
                 "<li>NASA JPL DE440s ephemeris via Skyfield; GeoNames place data via geonamescache.</li></ul>"))
