# -*- coding: utf-8 -*-
"""Vue globale : notations souveraines (données factuelles des agences)."""
import plotly.graph_objects as go

from . import ratings as rat
from .plot_theme import MUTED
from .ratings import NOTCH_ORD as _NOTCH_ORD

_NOTCH_ORD = _NOTCH_ORD

# Repères de l'échelle par agence (crans majeurs affichés sur les axes)
_TICKS = {
    "sp": ["AAA", "AA-", "A-", "BBB-", "BB-", "B-", "CCC-", "D"],
    "mo": ["Aaa", "Aa3", "A3", "Baa3", "Ba3", "B3", "Caa3", "C"],
    "fi": ["AAA", "AA-", "A-", "BBB-", "BB-", "B-", "CCC-", "D"],
}
_TICK_VALS = [0, 3, 6, 9, 12, 15, 18, 21]


def _rating_ord(v):
    return _NOTCH_ORD.get((v or "").strip())


def _key(layer):
    return {"S&P": "sp", "Moody's": "mo", "Fitch": "fi"}.get(layer, "sp")


def _ticks(layer):
    return _TICKS.get(_key(layer), _TICKS["sp"])


def world_map_ratings(layer, lang):
    rows = rat.load()
    k = _key(layer)
    iso, z, txt = [], [], []
    for code, r in rows.items():
        lab = (r.get(k + "_r") or "").strip()
        if not lab:
            continue
        ordv = _rating_ord(lab)
        if ordv is None:
            continue
        outl = (r.get(k + "_o") or "").strip()
        dat = (r.get(k + "_d") or "").strip()
        iso.append(code)
        z.append(ordv)
        txt.append(f"{code} \u00b7 {lab}" + (f" \u00b7 {outl}" if outl else "")
                   + (f" \u00b7 {dat}" if dat else ""))
    fig = go.Figure(go.Choropleth(
        locations=iso, z=z, text=txt, locationmode="ISO-3",
        colorscale=[[0, "#12805c"], [.22, "#4fa384"], [.42, "#9fc08e"],
                    [.58, "#ecc95f"], [.74, "#e0952e"], [.88, "#d06553"],
                    [1, "#a1322b"]],
        zmin=0, zmax=21,
        marker_line_color="#ffffff", marker_line_width=0.55,
        hovertemplate="%{text}<extra></extra>"))
    fig.update_traces(colorbar=dict(
        x=0.985, xanchor="right", y=0.5, len=0.76,
        tickvals=_TICK_VALS,
        ticktext=_ticks(layer),
        tickfont=dict(size=11, color=MUTED),
        outlinewidth=0,
        title=dict(text=(f"Cran ({layer})" if lang == "fr" else f"Notch ({layer})"),
                   font=dict(size=11, color=MUTED)),
        thickness=15))
    fig.update_layout(margin=dict(l=0, r=88, t=0, b=0), height=520,
                      geo=dict(bgcolor="rgba(0,0,0,0)", showframe=False,
                               showland=True, landcolor="#e6ebf4",
                               showcoastlines=True, coastlinecolor="#cdd7e5",
                               coastlinewidth=0.5,
                               projection=dict(type="natural earth")))
    return fig


def rating_distribution(layer, lang):
    rows = rat.load()
    k = _key(layer)
    ords = [_rating_ord((r.get(k + "_r") or "").strip()) for r in rows.values()
            if (r.get(k + "_r") or "").strip()]
    ords = [o for o in ords if o is not None]
    colors = ["#17936a" if o <= 9 else "#b97d10" if o <= 20 else "#d64550"
              for o in ords]
    fig = go.Figure(go.Histogram(
        x=ords,
        xbins=dict(start=-0.5, end=21.5, size=1),
        marker_color=colors,
        marker_line_color="rgba(255,255,255,.65)",
        marker_line_width=1.2,
        hovertemplate="%{x}<br>%{y} " +
                      ("pays<extra></extra>" if lang == "fr" else "countries<extra></extra>")))
    fig.update_layout(
        xaxis=dict(tickvals=_TICK_VALS,
                   ticktext=_ticks(layer),
                   tickfont=dict(size=10, color=MUTED),
                   showgrid=False, dtick=1),
        yaxis=dict(tickfont=dict(size=10, color=MUTED)),
        title=dict(text=(f"Rating distribution ({layer})" if lang == "en"
                         else f"Distribution des notations ({layer})"),
                   font=dict(size=12.5, color=MUTED)),
        margin=dict(l=40, r=20, t=48, b=60), height=430,
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    fig.update_xaxes(showgrid=True, gridcolor="#e3e8f1", linecolor="#e3e8f1")
    fig.update_yaxes(showgrid=True, gridcolor="#e3e8f1", linecolor="#e3e8f1")
    return fig


def grade_summary(df, layer):
    rows = rat.load()
    k = _key(layer)
    ig = spec = defw = unrated = 0
    for c in (df.country.unique() if df is not None else []):
        r = rows.get(c)
        v = ((r.get(k + "_r") or "").strip()) if r else ""
        if not v:
            unrated += 1
            continue
        o = _rating_ord(v)
        if o is None:
            defw += 1
        elif o <= 9:
            ig += 1
        elif o <= 20:
            spec += 1
        else:
            defw += 1
    return {"rated": ig + spec + defw, "ig": ig, "spec": spec,
            "def": defw, "unrated": unrated}
