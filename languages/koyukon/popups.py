# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Pop-ups: a click (or tap) on an underlined name opens a small panel of notes.

They are plain HTML <details> elements, so they work without JavaScript and on phones. In every moon's panel the
subsistence notes come first (what people hunted, fished, trapped, gathered and stored in that moon), then the
name and its sources, then the rock-art motif. Every note carries its source, and every Koyukon form that is not
attested in the Koyukon Athabaskan Dictionary carries a flag saying so.
"""
from __future__ import annotations

import html

import catholic as ca
import episcopal_notes as en
import orthodox as ox
from . import lore
from . import words as tw
import rockart
from . import subsistence as sb
from .theme import tn


def esc(t: str) -> str:
    return html.escape(t, quote=False)


def pop(label_html: str, body_html: str, right: bool = False, cls: str = "") -> str:
    """An underlined label that opens a panel. right=True opens it towards the left (for the right-hand edge)."""
    side = " sd-pop-r" if right else ""
    return (f"<details class='sd-pop{side} {cls}'><summary><span class='sd-chip'>{label_html}</span></summary>"
            f"<div class='sd-popbody'>{body_html}</div></details>")


def flag(w: dict) -> str:
    """A small flag: 'composed: check' or 'derived: check', or 'spelling: check' for an attested form whose letters
    could not be read clearly in the source ('' for a clearly attested one)."""
    if w.get("status", "attested") == "attested":
        if w.get("reading"):
            return (f" <span class='sd-flag' title='letters not clear in the source: "
                    f"{esc(w['reading'])}'>spelling: check</span>")
        return ""
    word = "composed" if w["status"] == "composed" else "derived"
    return f" <span class='sd-flag' title='{esc(tw.STATUS_LABEL[w['status']])}'>{word}: check</span>"


def word_line(w: dict) -> str:
    """One word: form, gloss, source, and for a composed or derived form the flag and how it was made."""
    lit = f", lit. '{esc(w['lit'])}'" if w.get("lit") else ""
    how = f"<div class='sd-pop-src'>{esc(w['how'])}</div>" if w.get("how") else ""
    how += _reading(w)
    return (f"<div class='sd-pop-text'>{tn(w['ut'])}{flag(w)}: {esc(w['gloss'])}{lit} "
            f"<span class='sd-pop-src'>({esc(tw.ref(w))})</span></div>{how}")


def _reading(w: dict) -> str:
    return (f"<div class='sd-pop-src'>Spelling to check: {esc(w['reading'])}.</div>" if w.get("reading") else "")


def _notes(rows) -> str:
    out = []
    for row in rows:
        if len(row) == 3:
            act, text, src = row
            tag = f"<b>{esc(sb.ACTIVITY_LABEL.get(act, act))}.</b> "
        else:
            text, src = row
            tag = ""
        out.append(f"<div class='sd-pop-text'>{tag}{esc(text)} <span class='sd-pop-src'>({esc(src)})</span></div>")
    return "".join(out)


def section(title: str, body: str) -> str:
    return f"<div class='sd-pop-h'>{esc(title)}</div>{body}" if body else ""


def moon_body(key: str, extra_html: str = "") -> str:
    m = tw.moon(key)
    src = f" <span class='sd-pop-src'>({esc(m['src'])})</span>" if m.get("src") else ""
    emb = (" · <b>embolismal</b>: added only in some years" if m.get("emb") else "")
    head = (f"<div class='sd-pop-title'>{tn(m['ut'])}{flag(m)}</div>"
            f"<div class='sd-pop-text'>{esc(m['greg'])} · '{esc(m['lit'])}'{src}{emb}</div>"
            + (f"<div class='sd-pop-src'>{esc(m['how'])}</div>" if m.get("how") else "") + _reading(m))
    subs = section("Subsistence this moon", _notes(sb.for_moon(key)))
    alts = "".join(f"<div class='sd-pop-text'>Also: {tn(a)}: '{esc(g)}'</div>" for a, g in m.get("alt", []))
    rec = (f"<div class='sd-pop-text'>Month {m['month']} of Jetté's sixteen "
           f"<span class='sd-pop-src'>({esc(m['src'])})</span></div>")
    name = section("The name", rec + _notes(m.get("notes", [])) + alts)
    if key == tw.SOLSTICE_KEY:
        name += section("The solstice", _notes(lore.SOLSTICE))
    warm = "one of the four warm moons" if key in tw.WARM else "one of the cold moons"
    mot = m.get("motif", "")
    rnote = lore.rockart_note(mot)
    art = section("Rock art", f"<div class='sd-pop-text'>{esc(rockart.MOTIFS.get(mot, ''))}. {esc(rnote[0])} "
                  f"<span class='sd-pop-src'>({esc(rnote[1])})</span></div>"
                  f"<div class='sd-pop-text sd-pop-src'>The paintings are at Moose Creek Bluff on the Tanana, not in "
                  f"Koyukon country; in this app the figure is decoration, and this is {warm}.</div>")
    return head + subs + extra_html + name + art


def moon(key: str, label_html: str | None = None, right: bool = False, extra_html: str = "") -> str:
    m = tw.moon(key)
    return pop(label_html or tn(m["ut"]), moon_body(key, extra_html), right)


def weekday(n: int, right: bool = False, label_html: str | None = None) -> str:
    w = tw.WEEKDAYS[n - 1]
    lit = f", lit. '{esc(w['lit'])}'" if w.get("lit") else ""
    body = (f"<div class='sd-pop-title'>Day {n} · {tn(w['ut'])}{flag(w)}</div>"
            f"<div class='sd-pop-text'>{esc(w['eng'])}{lit} "
            f"<span class='sd-pop-src'>({esc(tw.ref(w))})</span></div>"
            + (f"<div class='sd-pop-src'>{esc(w['how'])}</div>" if w.get("how") else "")
            + _reading(w)
            + "<div class='sd-pop-text'>All seven Koyukon day names are in the dictionary. The week turns on "
              "Sunday, Dzaanh Yeet 'in the day': Monday is 'after the day', Tuesday 'two days after the day', "
              "Wednesday 'between the days' and Saturday 'day toward the day'. Thursday and Friday are named "
              "from the Friday abstinence from meat, a Catholic name: Friday is 'that day when we do not eat "
              "meat'. Sky Moons starts the week on Sunday, so Sunday is Day 1.</div>")
    return pop(label_html or f"Day {n}", body, right)


def sky_body() -> str:
    moon_word = tn(tw.MOON_WORDS["moon"]["ut"])
    phases = "".join(word_line(tw.MOON_WORDS[k]) for k in ("new", "waxing", "half", "waxing_gibbous", "full",
                                                            "waning_gibbous")) + (
        "<div class='sd-pop-src'>The dictionary's verbs for the moon (KAD pp. 377, 550, 602, 698). The growing "
        "gibbous moon has no word of its own there; the app uses k'edołt'oł 'the moon is shining', flagged.</div>")
    sky_words = "".join(word_line(tw.MOON_WORDS[k]) for k in ("night_sun", "night_sun_u", "rising", "eclipse",
                                                               "moon_dog", "man_in_moon"))
    sky_words += "".join(word_line(w) for k, w in tw.SUN_WORDS.items() if k in ("sun", "day_sun", "solstice"))
    sky_words += "".join(word_line(w) for w in tw.SKY_WORDS.values())
    return (f"<div class='sd-pop-title'>{moon_word} · the moon</div>" + _notes(lore.SKY)
            + section("Phases of the moon", phases)
            + section("Reading the moon and stars", _notes(lore.MOON_SIGNS))
            + section("Moon, sun and sky words", sky_words)
            + section("Eclipses", _notes(lore.ECLIPSE))
            + f"<div class='sd-pop-text'>{rockart.img('raven_box', 54)}</div>")


def no_moon_body() -> str:
    w = tw.MOON_WORDS["new"]
    return ("<div class='sd-pop-title'>No moon seen</div><div class='sd-pop-text'>Shaded days are the last days of a "
            "moon, from the day before the new moon, when no moon is seen. Koyukon k'edotlt'ole 'the moon is not "
            f"out' ({esc(tw.ref(w))}).</div>")


def church_words_body() -> str:
    return ("<div class='sd-pop-title'>Denaahʉto' · the church year</div>"
            + "".join(word_line(w) for w in tw.CHURCH_WORDS.values())
            + "<div class='sd-pop-src'>These are church words written in the Koyukon Athabaskan Dictionary, most "
              "of them from Jetté's Nulato notes. Feast and season names are otherwise shown in English; no "
              "church words are made up for this app.</div>"
            + section("The Catholic mission at Nulato", _notes(lore.CATHOLIC_HISTORY)))


def round_body() -> str:
    return "<div class='sd-pop-title'>The yearly round</div>" + _notes(sb.ROUND)


def church_name(name: str, right: bool = False) -> str:
    """A feast, fast, saint's day, Sunday or season name: a pop-up with its summary when there is one."""
    note = en.note(name)
    if not note:
        return esc(name)
    body = (f"<div class='sd-pop-title'>{esc(name)}</div><div class='sd-pop-text'>{esc(note)}</div>"
            f"<div class='sd-pop-src'>{esc(en.CREDIT)}</div>")
    return pop(esc(name), body, right)


def orthodox_name(item, right: bool = False, when: str = "") -> str:
    """An Alaska Orthodox feast, fast or saint: a pop-up with its summary."""
    label = ox.RANK_LABEL.get(item.rank, "")
    end = f" It lasts until {item.end:%d %B %Y}." if item.end and item.kind == "fast" and when != item.end else ""
    body = (f"<div class='sd-pop-title'>{esc(item.name)}</div>"
            f"<div class='sd-pop-text'><b>{esc(label)}</b>{(' · ' + esc(when)) if when else ''}.{esc(end)}</div>"
            f"<div class='sd-pop-text'>{esc(ox.note(item))}</div>"
            f"<div class='sd-pop-src'>{esc(ox.CALENDAR_NOTE)} {esc(ox.CREDIT)}</div>")
    return pop(esc(item.name), body, right, cls="sd-orth")


def catholic_name(item, right: bool = False) -> str:
    """A Roman Catholic feast, fast, season or saint: a pop-up with its summary."""
    label = ca.RANK_LABEL.get(item.rank, "")
    obl = " · holy day of obligation" if item.obligation else ""
    body = (f"<div class='sd-pop-title'>{esc(item.name)}</div>"
            f"<div class='sd-pop-text'><b>{esc(label)}</b>{obl}</div>"
            f"<div class='sd-pop-text'>{esc(ca.note(item))}</div>"
            f"<div class='sd-pop-src'>{esc(ca.CREDIT)}</div>")
    return pop(esc(item.name), body, right, cls="sd-cath")
