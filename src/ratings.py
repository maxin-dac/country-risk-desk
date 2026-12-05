# -*- coding: utf-8 -*-
"""Notation souveraine : S&P / Moody's / Fitch (données publiées, CSV par agence).
Aucun calcul : chaque tuile affiche note + perspective + date telles que publiées."""
import csv
import html
import pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
_FILES = {"sp": "ratings_sp.csv", "mo": "ratings_moodys.csv", "fi": "ratings_fitch.csv"}
# Ordre d'affichage cohérent avec le reste de l'application (S&P, Moody's, Fitch)
AGENCIES = [("sp", "S&P"), ("mo", "Moody's"), ("fi", "Fitch")]

# Échelle ordinale des notations (crans 0 = meilleure … 21 = défaut)
NOTCH_ORD = {
    "AAA": 0, "AA+": 1, "AA": 2, "AA-": 3, "A+": 4, "A": 5, "A-": 6,
    "BBB+": 7, "BBB": 8, "BBB-": 9, "BB+": 10, "BB": 11, "BB-": 12,
    "B+": 13, "B": 14, "B-": 15, "CCC+": 16, "CCC": 17, "CCC-": 18,
    "CC": 19, "C": 20, "D": 21, "SD": 21, "RD": 21, "WD": 21,
    "Aaa": 0, "Aa1": 1, "Aa2": 2, "Aa3": 3, "A1": 4, "A2": 5, "A3": 6,
    "Baa1": 7, "Baa2": 8, "Baa3": 9, "Ba1": 10, "Ba2": 11, "Ba3": 12,
    "B1": 13, "B2": 14, "B3": 15, "Caa1": 16, "Caa2": 17, "Caa3": 18,
    "Ca": 19,
}

# Traduction des mois pour l'affichage des dates en français
_MONTHS_FR = {
    "january": "janvier", "february": "février", "march": "mars",
    "april": "avril", "may": "mai", "june": "juin", "july": "juillet",
    "august": "août", "september": "septembre", "october": "octobre",
    "november": "novembre", "december": "décembre",
}

_cache = None


def _load():
    """Retourne {iso: {sp_r, sp_o, sp_d, mo_r, ..., fi_d}} depuis les 3 CSV.
    Le résultat est mis en cache en mémoire pour éviter les relectures répétées.
    """
    global _cache
    if _cache is None:
        _cache = {}
        for key, fn in _FILES.items():
            p = DATA / fn
            if not p.exists():
                continue
            with open(p, encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    iso = (r.get("iso") or "").strip()
                    if not iso:
                        continue
                    row = _cache.setdefault(iso, {"country": r.get("country", "")})
                    row[key + "_r"] = (r.get("rating") or "").strip()
                    row[key + "_o"] = (r.get("outlook") or "").strip()
                    row[key + "_d"] = (r.get("date") or "").strip()
    return _cache


def load():
    return _load()


def country_ratings(iso):
    return _load().get(iso)


def country_rating(iso):
    return country_ratings(iso) or {}


def _out_cls(o):
    ol = (o or "").lower()
    return "withdrawn" if "withdrawn" in ol else ol


def _fmt_date(d, lang):
    """"21 March 2025" -> "21 mars 2025" en français (dates publiées en anglais)."""
    if not d:
        return d
    if lang != "fr":
        return d
    out = d
    for en, fr in _MONTHS_FR.items():
        if en in out.lower():
            # remplace en conservant la casse d'origine du premier caractère
            out = out.replace(en.title(), fr).replace(en.capitalize(), fr).replace(en, fr)
            break
    return out


def _grade(notch, lang):
    """Classification de marché standard (AAA…BBB- = investissement, en dessous = spéculatif)."""
    if notch is None:
        return "", ""
    if notch <= 9:
        return "gr-ig", ("Investissement" if lang == "fr" else "Investment grade")
    if notch <= 20:
        return "gr-spec", ("Spéculatif" if lang == "fr" else "Speculative")
    return "gr-def", ("Défaut" if lang == "fr" else "Default")


def rating_card(iso, lang):
    row = country_ratings(iso) or {}
    un = "Unrated" if lang == "en" else "Non noté"
    title = "Sovereign ratings" if lang == "en" else "Notation souveraine"
    tiles = []
    for key, name in AGENCIES:
        r = (row.get(key + "_r") or "").strip()
        o = (row.get(key + "_o") or "").strip()
        d = _fmt_date((row.get(key + "_d") or "").strip(), lang)

        r_h = html.escape(r)
        o_h = html.escape(o)
        d_h = html.escape(d)
        if r:
            notch = NOTCH_ORD.get(r)
            o_html = (f'<span class="ro out-{_out_cls(o)}">{o_h}</span>' if o
                      else '<span class="ro out-none">&mdash;</span>')
            g_cls, g_lab = _grade(notch, lang)
            grade_html = (f'<span class="gr {g_cls}">{html.escape(g_lab)}</span>'
                          if g_lab else "")
            if notch is not None:
                pct = round(notch / 21 * 100)
                scale_html = (f'<div class="rate-scale"><i style="left:{pct}%"></i></div>'
                              '<div class="rate-scale-lbl"><span>AAA</span>'
                              '<span>BBB</span><span>D</span></div>')
            else:
                scale_html = ""
            tiles.append(
                f'<div class="rate-tile has"><div class="ag">{html.escape(name)}</div>'
                f'<div class="rt">{r_h}</div>'
                f'<div class="rt-meta">{o_html}{grade_html}</div>{scale_html}'
                f'<div class="rd">{d_h}</div></div>')
        else:
            tiles.append(
                f'<div class="rate-tile no"><div class="ag">{html.escape(name)}</div>'
                f'<div class="rt none">{html.escape(un)}</div>'
                f'<span class="gr gr-none">{html.escape(un)}</span></div>')
    src = ("Source: Wikipedia - List of countries by credit rating (snapshot 2026-09-01)."
           if lang == "en" else
           "Source : Wikipedia - List of countries by credit rating (instantané 2026-09-01).")
    return ('<div class="brief rating"><h3>' + html.escape(title) + '</h3>'
            '<div class="rate-grid">' + "".join(tiles) + '</div>'
            '<div class="rate-src">' + html.escape(src) + '</div></div>')
