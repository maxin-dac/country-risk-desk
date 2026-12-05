# -*- coding: utf-8 -*-
"""Thème centralisé des graphiques Plotly (fond clair, unités dans le titre)."""

INK = "#14213b"
MUTED = "#64748f"
FAINT = "#94a0b5"
GRID = "#e3e8f1"
NAVY = "#17365c"
REFLINE = "rgba(100, 116, 143, .45)"
REFALERT = "rgba(198, 60, 60, .55)"
FONT = ("system-ui, -apple-system, 'Segoe UI', Roboto, "
        "'Helvetica Neue', Arial, sans-serif")

PALETTE = [
    "#2f6bd8", "#d4a72c", "#0f9bb0", "#7a5fd0", "#17936a",
    "#d0659a", "#6f8f28", "#9a5f3e", "#4a6fa5", "#e0952e",
    "#d64550", "#2aa198",
]

UNITS = {
    "Reserves": ("months of imports", "mois d'importations"),
    "Current account": ("% GDP", "% PIB"),
    "External debt": ("% GNI", "% RNB"),
    "Debt service": ("% exports", "% exports"),
    "GDP growth": ("%", "%"),
    "Inflation": ("%", "%"),
    "Fiscal balance": ("% GDP", "% PIB"),
    "Gen gov debt": ("% GDP", "% PIB"),
    "Gov debt": ("% GDP", "% PIB"),
    "Unemployment": ("%", "%"),
    "Youth unemployment": ("%", "%"),
    "Political stability": ("index -2.5 to 2.5", "indice -2,5 à 2,5"),
    "Control of corruption": ("index -2.5 to 2.5", "indice -2,5 à 2,5"),
    "Rule of law": ("index -2.5 to 2.5", "indice -2,5 à 2,5"),
    "Regulatory quality": ("index -2.5 to 2.5", "indice -2,5 à 2,5"),
    "Gini": ("index 0-100", "indice 0-100"),
    "Dependency ratio": ("%", "%"),
    "Commodity dependence": ("% exports", "% exports"),
    "Risk score": ("/100", "/100"),
}


def unit_suffix(indicator, lang="en"):
    u = UNITS.get(indicator)
    if not u:
        return ""
    return "(" + u[1 if lang == "fr" else 0] + ")"


def apply_theme(fig, title="", unit=None, y_indicator=None, showlegend=False):
    if unit is None and y_indicator:
        unit = unit_suffix(y_indicator)
    if unit:
        if not title:
            title = unit
        elif unit not in title:
            title = f"{title} {unit}"
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=INK, size=11.5, family=FONT),
        title=dict(text=title, font=dict(size=12.5, color=MUTED), x=0.02),
        margin=dict(l=50, r=30, t=42, b=42),
        showlegend=showlegend,
        hovermode="x unified",
        spikedistance=-1,
        hoverlabel=dict(bgcolor="#ffffff", bordercolor="#d8e0ec",
                        font=dict(color=INK, family=FONT, size=11.5),
                        align="left"),
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, zeroline=False,
                     linecolor=GRID, tickfont=dict(color=MUTED, size=10),
                     spikethickness=1, spikecolor="#b7c6dd",
                     spikemode="across", showspikes=True)
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zeroline=False,
                     linecolor=GRID, tickfont=dict(color=MUTED, size=10))
    return fig
