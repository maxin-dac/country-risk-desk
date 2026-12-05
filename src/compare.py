# -*- coding: utf-8 -*-
"""Mode comparaison - graphiques Plotly et tableau croisé."""
import html

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.i18n import RISK_ORDER, cname, iname, t
from src.plot_theme import INK, MUTED, PALETTE, REFLINE, REFALERT, apply_theme, unit_suffix

COLORS = PALETTE

IND_ORDER = list(RISK_ORDER)

# Indicateurs dont la valeur peut être négative : ligne de référence à 0 utile
_NEGATIVE_OK = {"Current account", "Fiscal balance", "GDP growth"}


def _latest(df):
    return (df.dropna(subset=["date"])
              .sort_values("date")
              .groupby(["country", "indicator"], as_index=False).tail(1))


def line_chart(df, indicator, countries, lang, title=None):
    fig = go.Figure()
    sub = df[(df.indicator == indicator) & (df.country.isin(countries))].copy()
    sub["year"] = pd.to_datetime(sub["date"], errors="coerce").dt.year
    single = len([c for c in countries
                  if not sub[sub.country == c].empty]) == 1
    for i, c in enumerate(countries):
        d = sub[sub.country == c].sort_values("year")
        if d.empty:
            continue
        color = COLORS[i % len(COLORS)]
        fill = "tozeroy" if single else None
        fillcolor = f"rgba(47, 107, 216, .10)" if single else None
        fig.add_trace(go.Scatter(
            x=d.year, y=d.value, mode="lines+markers",
            name=cname(c, lang),
            marker=dict(size=6, color=color,
                        line=dict(color="#ffffff", width=1.5)),
            line=dict(color=color, width=2.8,
                      shape="spline", smoothing=.7),
            fill=fill, fillcolor=fillcolor,
            hovertemplate="%{y:.2f}<extra>%{fullData.name}</extra>",
        ))
    if indicator in _NEGATIVE_OK:
        fig.add_hline(y=0, line_dash="dot", line_color=REFLINE)
    fig = apply_theme(fig, title=title or iname(indicator, lang),
                      unit=unit_suffix(indicator, lang))
    fig.update_layout(showlegend=True,
                      legend=dict(orientation="h", yanchor="bottom", y=-.22,
                                  xanchor="center", x=0.5,
                                  bgcolor="rgba(0,0,0,0)",
                                  font=dict(color=MUTED, size=10.5)),
                      dragmode=False)
    return fig


def latest_pivot(df, countries, lang, latest=None):
    lat = latest if latest is not None else _latest(df)
    sub = lat[lat.country.isin(countries)]
    piv = sub.pivot(index="country", columns="indicator", values="value")
    piv = piv.reindex([c for c in countries if c in set(piv.index)])
    piv.index = [f"{cname(c, lang)} ({c})" for c in piv.index]

    def _lab(ind):
        base = iname(ind, lang)
        u = unit_suffix(ind, lang)
        return base if u and base.endswith(u) else base + u
    piv = piv[[c for c in piv.columns if c in RISK_ORDER]]
    piv = piv.rename(columns={c: _lab(c) for c in piv.columns})
    return piv[[c for c in [_lab(i) for i in IND_ORDER
                            if i in df.indicator.unique()]
                if c in piv.columns]]


def positioning_scatter(df, countries, lang, latest=None):
    lat = latest if latest is not None else _latest(df)
    xs, ys, names, cols = [], [], [], []
    for i, c in enumerate(countries):
        g = lat[(lat.country == c) & (lat.indicator == "GDP growth")].value
        n = lat[(lat.country == c) & (lat.indicator == "Inflation")].value
        if len(g) and len(n):
            xs.append(float(g.iloc[0]))
            ys.append(float(n.iloc[0]))
            names.append(cname(c, lang))
            cols.append(COLORS[i % len(COLORS)])
    fig = go.Figure(go.Scatter(
        x=xs, y=ys, mode="markers+text", text=names,
        textposition="top center",
        textfont=dict(color=INK, size=10.5),
        marker=dict(size=11, color=cols, opacity=0.88,
                    line=dict(color="rgba(255,255,255,.85)", width=1)),
    ))
    fig.add_hline(y=5, line_dash="dash", line_color=REFALERT)
    fig.add_vline(x=0, line_dash="dash", line_color=REFALERT)
    fig = apply_theme(fig, title=t("compare_map", lang), unit="(%)")
    fig.update_xaxes(title=t("axis_growth", lang))
    fig.update_yaxes(title=t("axis_inflation", lang))
    return fig


def _plural_signals(n, lang):
    if lang == "fr":
        return f"{n} signal" if n <= 1 else f"{n} signaux"
    return f"{n} signal" if n == 1 else f"{n} signals"


def _sig_class(n):
    if n <= 0:
        return "s0"
    return "s1" if n <= 2 else "s2"


def render_compare(df, countries, lang):
    if len(countries) < 2:
        st.info(t("compare_hint", lang))
        return

    latest = _latest(df)
    sig_counts = _signal_counts(latest, countries)
    ranked = sorted(countries, key=lambda c: sig_counts.get(c, 0), reverse=True)
    chips = " ".join(
        f'<span class="sig {_sig_class(sig_counts.get(c, 0))}">'
        f'{cname(c, lang)} · <b>{sig_counts.get(c, 0)}</b></span>'
        for c in ranked)
    sig_title = ("Signaux de seuils actifs" if lang == "fr"
                 else "Active threshold signals")
    st.markdown(
        f'<div class="sigband"><span class="sig-title">{sig_title}</span>'
        f'<span class="sig-chips">{chips}</span></div>', unsafe_allow_html=True)
    st.caption(("Nombre de règles documentées déclenchées par les dernières valeurs "
                "publiées — décompte factuel, pas un score."
                if lang == "fr" else
                "Number of documented rules triggered by the latest published values "
                "— a factual count, not a score."))
    inds = [i for i in IND_ORDER if i in set(df.indicator)]
    for start in range(0, len(inds), 2):
        pair = inds[start:start + 2]
        cols = st.columns(len(pair))
        for j, ind in enumerate(pair):
            with cols[j]:
                st.plotly_chart(line_chart(df, ind, countries, lang),
                                width="stretch",
                                config={"displayModeBar": False})
    st.markdown(f"<h3>{t('compare_latest', lang)}</h3>", unsafe_allow_html=True)
    st.markdown(latest_table_html(latest_pivot(df, countries, lang, latest=latest)),
                unsafe_allow_html=True)
    st.markdown(f"<h3>{t('compare_map', lang)}</h3>", unsafe_allow_html=True)
    st.plotly_chart(positioning_scatter(df, countries, lang, latest=latest),
                    width="stretch", config={"displayModeBar": False})


def latest_table_html(piv):
    def fmt(v):
        return '<td class="z">-</td>' if pd.isna(v) else f"<td>{v:.1f}</td>"

    head = "".join(f"<th>{html.escape(str(c))}</th>" for c in piv.columns)
    body = "".join(
        f'<tr><th>{html.escape(str(idx))}</th>{"".join(fmt(v) for v in row)}</tr>'
        for idx, row in piv.iterrows())
    return ('<div class="ltable-wrap"><table class="ltable">'
            f'<thead><tr><th></th>{head}</tr></thead><tbody>{body}</tbody>'
            '</table></div>')


def _signal_counts(latest, countries):
    """Nombre de règles de seuils déclenchées par les dernières valeurs publiées.
    Accepte un DataFrame 'latest' pré-calculé pour éviter le groupby redondant.
    Décompte factuel et documenté - pas un score."""
    from .alerts import RULES
    out = {}
    for c in countries:
        sub = latest[latest.country == c]
        n = 0
        for rule in RULES:
            v = pd.to_numeric(sub[sub.indicator == rule["indicator"]]["value"], errors="coerce")
            n += int(v.map(rule["cond"]).fillna(False).sum())
        out[c] = n
    return out
