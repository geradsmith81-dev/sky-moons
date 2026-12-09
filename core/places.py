# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Place search (GeoNames cities with 15,000+ people, via geonamescache) with time zones.

The starting places (presets) of each language are in languages/<language>/places.py.
"""
from __future__ import annotations

import unicodedata
from functools import lru_cache

AK = "America/Anchorage"


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower().strip()


@lru_cache(maxsize=1)
def _cities() -> list[dict]:
    try:
        import geonamescache
    except ImportError:
        return []
    gc = geonamescache.GeonamesCache()
    countries = gc.get_countries()
    states = gc.get_us_states()
    out = []
    for c in gc.get_cities().values():
        cc = c["countrycode"]
        region = states.get(c.get("admin1code", ""), {}).get("name", "") if cc == "US" else ""
        out.append({"name": c["name"], "country": cc,
                    "country_name": countries.get(cc, {}).get("name", cc), "region": region,
                    "lat": float(c["latitude"]), "lon": float(c["longitude"]), "tz": c["timezone"],
                    "pop": int(c["population"]), "key": _norm(c["name"]),
                    "alt": "|" + "|".join(_norm(a) for a in c.get("alternatenames", []) if a) + "|"})
    out.sort(key=lambda r: -r["pop"])
    return out


def search(query: str, limit: int = 12) -> list[dict]:
    """Exact name matches first, then alternate names, then prefixes; larger cities first."""
    q = _norm(query)
    if not q:
        return []
    cities = _cities()
    exact = [c for c in cities if c["key"] == q]
    alt = [c for c in cities if c["key"] != q and f"|{q}|" in c["alt"]]
    pref = [c for c in cities if c["key"] != q and c["key"].startswith(q) and f"|{q}|" not in c["alt"]]
    seen, out = set(), []
    for c in exact + alt + pref:
        k = (c["name"], c["country"], round(c["lat"], 2))
        if k not in seen:
            seen.add(k)
            out.append(c)
        if len(out) >= limit:
            break
    return out


def label(p: dict) -> str:
    parts = [p["name"]]
    if p.get("region"):
        parts.append(p["region"])
    parts.append(p.get("country_name") or p.get("country", ""))
    return ", ".join(x for x in parts if x)
