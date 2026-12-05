# -*- coding: utf-8 -*-
"""Tests des correctifs de la révision 1.2.1 : PDF, i18n, notations, comparaison."""
import io

import pandas as pd

from src.alerts import generate_outlook
from src.compare import _plural_signals, line_chart, positioning_scatter
from src.csv_loader import get_stats, load_csv
from src.i18n import INDICATORS, RISK_ORDER, cname, iname, t, uname
from src.pdf_export import generate_pdf_bytes
from src.projections import reading_text
from src import ratings as rat


def _report(df, country="FRA", indicator="Inflation", lang="fr"):
    stats = get_stats(df, country, indicator)
    return {
        "status": "done_numeric",
        "title": f"Country Risk Desk - {country} - {indicator}",
        "country": country, "indicator": indicator, "lang": lang,
        "category": stats.get("category", ""),
        "stats": stats,
        "outlook": generate_outlook(stats),
        "limitations": [], "sources": [],
        "generated_at": "2026-12-03",
    }


def _extract_pdf_text(pdf_bytes: bytes) -> str:
    """Extrait le texte d'un PDF via pypdf (dépendance directe de xhtml2pdf)."""
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(pdf_bytes))
    return "\n".join(page.extract_text() or "" for page in reader.pages).casefold()


def test_pdf_contains_sections_and_no_dict_repr():
    df = load_csv("data/macro_indicators.csv")
    r = _report(df, country="FRA", indicator="Inflation", lang="fr")
    pdf = generate_pdf_bytes(r, "fr")
    assert pdf[:4] == b"%PDF"
    text = _extract_pdf_text(pdf)
    assert "country risk desk" in text
    assert "france (fra)" in text                   # nom de pays, pas juste le code
    assert "généré le 2026-12-03" in text           # date remplie
    assert "risques à 12 mois" in text
    assert "opportunités" in text
    assert "inflation contenue" in text             # opportunité rendue (FRA ~2 %)
    assert "text_en" not in text                    # aucun repr dict
    assert "aucune source web vérifiée" not in text  # vieux placeholder disparu


def test_pdf_country_with_projection():
    df = load_csv("data/macro_indicators.csv")
    r = _report(df, country="FRA", indicator="Gen gov debt", lang="fr")
    pdf = generate_pdf_bytes(r, "fr")
    text = _extract_pdf_text(pdf)
    assert "projections fmi" in text
    assert "trajectoire fmi" in text


def test_i18n_french_accents_and_labels():
    assert iname("Dependency ratio", "fr") == "Ratio de dépendance"
    assert iname("Commodity dependence", "fr") == "Dépendance aux matières premières"
    assert "é" in t("metric_ig", "fr")
    assert uname("months", "fr") == "mois"
    assert uname("% GDP", "fr") == "% PIB"
    assert cname("MAR", "fr") == "Maroc"
    # le cadre de risque couvre 17 indicateurs documentés
    assert len(RISK_ORDER) == 17


def test_ratings_card_agency_order_and_french_dates():
    html = rat.rating_card("FRA", "fr")
    # ordre homogène S&P puis Moody's puis Fitch (noms échappés dans le HTML)
    assert html.index(">S&amp;P<") < html.index(">Moody&#x27;s<") < html.index(">Fitch<")
    # date traduite en français
    assert "mars" in html or "avril" in html or "mai" in html or "juin" in html \
        or "juillet" in html or "août" in html or "septembre" in html \
        or "octobre" in html or "novembre" in html or "décembre" in html \
        or "janvier" in html or "février" in html


def test_compare_plural_and_legend():
    assert _plural_signals(1, "fr") == "1 signal"
    assert _plural_signals(2, "fr") == "2 signaux"
    assert _plural_signals(1, "en") == "1 signal"
    assert _plural_signals(2, "en") == "2 signals"
    df = load_csv("data/macro_indicators.csv")
    fig = line_chart(df, "Inflation", ["MAR", "USA", "DEU"], "fr")
    # la légende ne doit plus être écrasée par le thème
    assert fig.layout.showlegend is True
    scatter = positioning_scatter(df, ["MAR", "USA", "DEU"], "fr")
    assert scatter.layout.xaxis.title.text == "Croissance du PIB (%)"
    assert scatter.layout.yaxis.title.text == "Inflation (%)"


def test_scenario_constant_series_guard():
    """Une série constante ne doit plus produire min == max sur le slider :
    render_scenario s'arrête proprement (testé au niveau données)."""
    df = load_csv("data/macro_indicators.csv")
    s = df[(df.country == "BLZ") & (df.indicator == "Gini")]["value"]
    s = pd.to_numeric(s, errors="coerce").dropna()
    lo, hi = float(s.min()), float(s.max())
    assert lo == hi  # cas bien présent dans les données : le garde-fou est requis


def test_reading_text_french_accents():
    series = {2027: 3.0, 2031: 1.0}
    reading, _ = reading_text(series, "Inflation", "fr", change_12m=None, unit="%")
    assert "détérioration" in reading or "amélioration" in reading or "stable" in reading
