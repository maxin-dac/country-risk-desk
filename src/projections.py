# -*- coding: utf-8 -*-
"""Projections FMI (WEO 2027-2031) : lecture de trajectoire + détection de divergence."""
import pathlib

import pandas as pd

PROJ_PATH = pathlib.Path(__file__).resolve().parent.parent / "data" / "imf_projections.csv"


HIGHER_IS_WORSE = {
    "Inflation", "Gen gov debt", "Gov debt", "External debt", "Debt service",
    "Unemployment", "Youth unemployment", "Gini", "Dependency ratio",
    "Commodity dependence",
}

_cache = {}


def _load():
    if "df" not in _cache:
        if PROJ_PATH.exists():
            _cache["df"] = pd.read_csv(PROJ_PATH)
        else:
            _cache["df"] = pd.DataFrame(
                columns=["country", "indicator", "year", "value", "unit"])
    return _cache["df"]


def get_series(country, indicator):
    df = _load()
    s = df[(df.country == country) & (df.indicator == indicator)]
    if s.empty:
        return {}, ""
    unit = str(s.iloc[0].get("unit", ""))
    return dict(zip(s.year.astype(int), s.value.astype(float))), unit


def reading_text(series, indicator, lang, change_12m=None, unit=""):
    """Phrase de lecture (et divergence éventuelle) à partir des valeurs projetées.

    Partagée entre le rendu HTML du brief et l'export PDF.
    """
    years = sorted(series)
    first, last = years[0], years[-1]
    v0, v1 = series[first], series[last]
    delta = v1 - v0
    rising_good = indicator not in HIGHER_IS_WORSE
    trend = "flat" if abs(delta) < 0.5 else ("up" if delta > 0 else "down")

    if lang == "fr":
        if trend == "flat":
            reading = f"Trajectoire FMI stable : autour de {v1:.1f} {unit} d'ici {last}."
        elif (delta > 0) == rising_good:
            reading = (f"Trajectoire FMI en amélioration : {v0:.1f} ({first}) "
                       f"→ {v1:.1f} {unit} ({last}).")
        else:
            reading = (f"Trajectoire FMI en détérioration : {v0:.1f} ({first}) "
                       f"→ {v1:.1f} {unit} ({last}).")
    else:
        if trend == "flat":
            reading = f"IMF trajectory stable: around {v1:.1f} {unit} by {last}."
        elif (delta > 0) == rising_good:
            reading = (f"IMF trajectory improving: {v0:.1f} ({first}) "
                       f"-> {v1:.1f} {unit} ({last}).")
        else:
            reading = (f"IMF trajectory deteriorating: {v0:.1f} ({first}) "
                       f"-> {v1:.1f} {unit} ({last}).")

    divergence = ""
    if change_12m is not None and abs(change_12m) > 2 and abs(delta) > 2:
        if (change_12m > 0) != (delta > 0):
            divergence = (
                " Divergence : la tendance récente (12 mois) s'inverse dans la "
                "trajectoire FMI - retournement attendu."
                if lang == "fr" else
                " Divergence: the recent 12-month trend reverses in the IMF "
                "trajectory - a turning point is expected.")
    return reading, divergence


def _sparkline(series, unit):
    years = sorted(series)
    if len(years) < 2:
        return ""
    vals = [series[y] for y in years]
    lo, hi = min(vals), max(vals)
    span = (hi - lo) or 1.0
    w, h = 560, 120
    pad = 16
    xs = [pad + i * (w - 2 * pad) / (len(years) - 1) for i in range(len(years))]
    ys = [h - 22 - (v - lo) / span * (h - 44) for v in vals]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    area = (f"M {xs[0]:.1f},{h - 22} L " +
            " L ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys)) +
            f" L {xs[-1]:.1f},{h - 22} Z")
    dots = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#fff" '
        f'stroke="#2f6bd8" stroke-width="2">'
        f'<title>{yr}: {v:.1f} {unit}</title></circle>'
        for x, y, yr, v in zip(xs, ys, years, vals))
    last = (f'<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="4.6" fill="#1f4fae">'
            f'<title>{years[-1]}: {vals[-1]:.1f} {unit}</title></circle>')
    labels = "".join(
        f'<text x="{x:.1f}" y="{h - 6}" font-size="9" fill="#7c8aa3" '
        f'text-anchor="middle">{yr}</text>'
        for x, yr in zip(xs, years))
    return (f'<div class="spark-box">'
            f'<svg viewBox="0 0 {w} {h}" style="width:100%;max-width:640px;display:block">'
            f'<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#2f6bd8" stop-opacity=".22"/>'
            f'<stop offset="1" stop-color="#2f6bd8" stop-opacity="0"/>'
            f'</linearGradient></defs>'
            f'<path d="{area}" fill="url(#sg)"/>'
            f'<polyline points="{pts}" fill="none" stroke="#2f6bd8" '
            f'stroke-width="2.4" stroke-linejoin="round" '
            f'stroke-linecap="round"/>{dots}{last}{labels}</svg></div>')


def projections_html(country, indicator, lang, change_12m=None, unit=""):
    series, punit = get_series(country, indicator)
    unit = unit or punit
    if not series:
        return ('<div class="insufficient">'
                + ("No IMF projection available for this indicator."
                   if lang == "en"
                   else "Pas de projection FMI disponible pour cet indicateur.")
                + '</div>')
    reading, divergence = reading_text(series, indicator, lang,
                                       change_12m=change_12m, unit=unit)
    chips = " · ".join(f"{yr}: {series[yr]:.1f}" for yr in sorted(series)) \
        + (f" {unit}" if unit else "")
    return (f'<p class="kv">{reading}{divergence}</p>'
            f'<div class="deltaline" style="margin:.4rem 0">{chips}</div>'
            + _sparkline(series, unit))
