# -*- coding: utf-8 -*-
"""Composants d'interface : chargement du thème, header, sidebar, footer."""
import pathlib

import streamlit as st

_CSS_PATH = pathlib.Path(__file__).resolve().parent.parent / "assets" / "theme.css"


def load_css():
    raw = _CSS_PATH.read_text(encoding="utf-8") if _CSS_PATH.exists() else ""
    st.markdown("<style>\n" + raw + "\n</style>", unsafe_allow_html=True)


MARK_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"/>'
    '<path d="M2 12h20"/>'
    '<path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 '
    '15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'
    "</svg>"
)

_GLOBE_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/>'
    '<path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 '
    '15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'
    "</svg>"
)

_CHART_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M3 3v16a2 2 0 0 0 2 2h16"/>'
    '<path d="M7 15l4-6 4 3 5-8"/>'
    "</svg>"
)

_SHIELD_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 22s8-3.6 8-10V5l-8-3-8 3v7c0 6.4 8 10 8 10z"/>'
    '<path d="M9 11.5l2 2 4-4.5"/>'
    "</svg>"
)

_GITHUB_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/>'
    '<path d="M9 18c-4.51 2-5-2-7-2"/>'
    "</svg>"
)

_LINKEDIN_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/>'
    '<rect x="2" y="9" width="4" height="12"/>'
    '<circle cx="4" cy="4" r="2"/>'
    "</svg>"
)


def app_header(lang, today, version_str, n_countries, n_indicators):
    fr = lang == "fr"
    tag = ("Lecture factuelle du risque souverain : macroéconomie, notations "
           "agences et projections du FMI") if fr else (
        "Factual reading of sovereign risk: macroeconomics, agency ratings "
        "and IMF projections")
    eco = ("économies", "economies")[0 if fr else 1]
    ind = ("indicateurs", "indicators")[0 if fr else 1]
    src = ("Sources officielles", "Official sources")[0 if fr else 1]
    k_date = ("Consulté le", "Accessed on")[0 if fr else 1]
    k_ver = ("Version", "Version")[0 if fr else 1]
    cov = (
        f'<span class="hdr-pill"><span class="ic">{_GLOBE_SVG}</span>'
        f'<span><b>{n_countries}</b> {eco}</span></span>'
        f'<span class="hdr-pill green"><span class="ic">{_CHART_SVG}</span>'
        f'<span><b>{n_indicators}</b> {ind}</span></span>'
        f'<span class="hdr-pill gold"><span class="ic">{_SHIELD_SVG}</span>'
        f'<span>{src}</span></span>'
    )
    return f"""
<div class="hdr">
  <div class="hdr-brand">
    <span class="hdr-mark">{MARK_SVG}</span>
    <div>
      <div class="hdr-title">Country Risk <em>Desk</em></div>
      <div class="hdr-tag">{tag}</div>
    </div>
  </div>
  <div class="hdr-side">
    <div class="hdr-k">{k_date}</div>
    <div class="hdr-date">{today}</div>
    <div class="hdr-k" style="margin-top:.3rem">{k_ver}</div>
    <div>{version_str}</div>
  </div>
</div>
<div class="hdr-coverage">{cov}</div>"""


def sidebar_about(lang, version_str):
    fr = lang == "fr"
    about = (
        "Tableau de bord du risque souverain : chaque affirmation provient de "
        "données publiées et de règles de seuils documentées, sans score opaque "
        "ni jugement. Ne constitue pas un conseil en investissement."
    ) if fr else (
        "A sovereign risk monitoring desk: every statement comes from published "
        "data and documented threshold rules, with no opaque scoring and no "
        "judgement. Not investment advice."
    )
    sources = (
        ["Banque mondiale — Open Data", "FMI — Perspectives de l'économie mondiale",
         "Banque mondiale — Worldwide Governance Indicators",
         "Notations : S&amp;P, Moody's, Fitch (instantané 2026-09-01)"]
    ) if fr else (
        ["World Bank — Open Data", "IMF — World Economic Outlook",
         "World Bank — Worldwide Governance Indicators",
         "Ratings: S&amp;P, Moody's, Fitch (snapshot 2026-09-01)"]
    )
    items = "".join(f"<li>{s}</li>" for s in sources)
    scale_title = ("Échelle de notation", "Rating scale")[0 if fr else 1]
    best = ("Meilleure note", "Best grade")[0 if fr else 1]
    worst = ("Défaut", "Default")[0 if fr else 1]
    return f"""
<div class="sb-brand">
  <span class="sb-mark">{MARK_SVG}</span>
  <div>
    <div class="sb-name">Country Risk Desk</div>
    <div class="sb-ver">{version_str}</div>
  </div>
</div>
<h3>{("À propos", "About")[0 if fr else 1]}</h3>
<p>{about}</p>
<h3>{("Sources de données", "Data sources")[0 if fr else 1]}</h3>
<ul>{items}</ul>
<div class="sb-scale">
  <div class="t">{scale_title}</div>
  <div class="sb-bar"></div>
  <div class="sb-bar-lbl"><span>AAA · {best}</span><span>{worst} · D</span></div>
</div>"""


def app_footer(lang, today):
    fr = lang == "fr"
    note = (
        "<b>Avertissement.</b> Country Risk Desk restitue des données publiées "
        "(Banque mondiale, FMI, agences de notation) au travers de règles de seuils "
        "documentées. Les lectures produites sont factuelles et ne constituent ni un "
        "conseil en investissement ni une opinion de crédit."
    ) if fr else (
        "<b>Disclaimer.</b> Country Risk Desk restates published data (World Bank, "
        "IMF, rating agencies) through documented threshold rules. Its readings are "
        "factual and constitute neither investment advice nor credit opinion."
    )
    copyright_ = "© 2026 Maxime NDACLEU"
    github = (f'<a href="https://github.com/maxin-dac" target="_blank" rel="noopener">'
              f'{_GITHUB_SVG} GitHub</a>')
    linkedin = (f'<a href="https://www.linkedin.com/in/maximendacleu" target="_blank" '
                f'rel="noopener">{_LINKEDIN_SVG} LinkedIn</a>')
    meta = (f"Moteur déterministe · Données au {today}" if fr
            else f"Deterministic engine · Data as of {today}")
    return f"""
<div class="foot">
  <div class="foot-top">
    <div class="foot-note">{note}</div>
    <div class="foot-social">{github}{linkedin}</div>
  </div>
  <div class="foot-meta">{copyright_} &nbsp;·&nbsp; {meta}</div>
</div>"""
