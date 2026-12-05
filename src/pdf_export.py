# -*- coding: utf-8 -*-
"""Export PDF bilingue du brief pays (xhtml2pdf).

Aligné sur le modèle de données déterministe actuel :
stats (csv_loader), outlook (alerts), projections FMI, notations souveraines.
"""
import datetime
import html
from io import BytesIO

from xhtml2pdf import pisa

from src.i18n import HIGHER_IS_WORSE, INDICATORS, cname, iname, t, uname
from src.projections import get_series, reading_text

_RATING_SOURCE = {
    "en": "Ratings: Wikipedia - List of countries by credit rating (snapshot 2026-09-01).",
    "fr": "Notations : Wikipedia - List of countries by credit rating (instantané 2026-09-01).",
}


def _li_text(items, lang, empty_msg):
    """Liste à puces à partir des éléments {text_en, text_fr} des règles."""
    if not items:
        return f'<p class="insufficient">{html.escape(empty_msg)}</p>'
    out = []
    for it in items:
        text = (it.get("text_fr") if lang == "fr" else it.get("text_en")) or ""
        out.append(f'<li>{html.escape(text)}</li>')
    return f'<ul>{"".join(out)}</ul>'


def _deltas(s, lang):
    """Ligne de variations (3 mois / 12 mois / médiane régionale / tendance)."""
    parts = []
    if s.get("change_3m_pct") is not None:
        parts.append(f"{s['change_3m_pct']:+.1f}% {t('d3', lang)}")
    if s.get("change_12m_pct") is not None:
        parts.append(f"{s['change_12m_pct']:+.1f}% {t('d12', lang)}")
    if s.get("regional_median") is not None:
        parts.append(f"{t('reg_median', lang)}: {s['regional_median']:.2f} "
                     f"{uname(s.get('unit', ''), lang)} - "
                     f"{t('pos_' + s.get('regional_position', 'near'), lang)}")
    tr = s.get("trend_5y_norm")
    if tr is not None:
        worse = s.get("indicator") in HIGHER_IS_WORSE
        if abs(tr) < 0.02:
            lab = "stable" if lang == "en" else "stable"
        elif (tr > 0) == worse:
            lab = "deteriorating" if lang == "en" else "en détérioration"
        else:
            lab = "improving" if lang == "en" else "en amélioration"
        parts.append(("5-yr trend: " if lang == "en" else "Tendance 5 ans : ") + lab)
    return " · ".join(parts)


def _projections_block(country, indicator, lang, change_12m, unit):
    series, punit = get_series(country, indicator)
    unit = unit or punit
    if not series:
        return ""
    reading, divergence = reading_text(series, indicator, lang,
                                       change_12m=change_12m, unit=unit)
    chips = " · ".join(f"{yr}: {series[yr]:.1f}" for yr in sorted(series))
    return (f'<h2>05 · {t("sec_proj", lang)}</h2>'
            f'<p>{html.escape(reading + divergence)}</p>'
            f'<p class="mono">{html.escape(chips)}</p>')


def generate_pdf_bytes(r, lang="en"):
    """Rend le brief en PDF (bytes). r est le rapport produit par assemble_report."""
    if r.get("status") == "error":
        doc = f"<h1>{t('error', lang)}</h1><p>{html.escape(str(r.get('error', '')))}</p>"
    else:
        s, out = r.get("stats", {}), r.get("outlook", {})
        c, i = r.get("country", ""), r.get("indicator", "")
        c_name = cname(c, lang)
        c_label = f"{c_name} ({c})" if c_name != c else c
        i_label = iname(i, lang) if i in INDICATORS else i
        unit = uname(s.get("unit", ""), lang)
        big = (f"{s.get('latest_value', 0):.2f} {unit} ({s.get('latest_date', '')})"
               if s.get("available") else t("insufficient", lang))
        deltas = _deltas(s, lang)
        generated = r.get("generated_at") or datetime.date.today().isoformat()
        data_source = s.get("source", "")
        risks = _li_text(
            out.get("risks", []), lang,
            "No risk signal triggered for this indicator (thresholds not crossed)"
            if lang == "en" else
            "Aucun signal de risque déclenché pour cet indicateur (seuils non franchis)")
        opps = _li_text(
            out.get("opportunities", []), lang,
            "No opportunity signal triggered for this indicator (thresholds not crossed)"
            if lang == "en" else
            "Aucune opportunité détectée pour cet indicateur (seuils non franchis)")
        uncer = _li_text(
            out.get("uncertainties", []), lang, "-")
        proj = _projections_block(c, i, lang, s.get("change_12m_pct"), unit)
        sources = [x for x in (
            f"Data: {data_source}" if lang == "en" else f"Données : {data_source}" if data_source else "",
            _RATING_SOURCE[lang],
            "Projections: IMF WEO (April 2026)" if lang == "en"
            else "Projections : FMI WEO (avril 2026)",
        ) if x]
        src_html = "".join(f"<li>{html.escape(x)}</li>" for x in sources)
        doc = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<style>
@page {{size: a4; margin: 1.8cm 1.6cm;}}
body {{font-family: Helvetica, Arial, sans-serif; font-size: 10px; color: #14201B; line-height: 1.5;}}
.mono, .eyebrow, h2, .chip, footer {{font-family: Courier, monospace;}}
header {{border-bottom: 2px solid #14201B; padding-bottom: 6px; margin-bottom: 12px;}}
.eyebrow {{font-size: 8px; color: #5C6F66; text-transform: uppercase;}}
h1 {{font-size: 18px; text-transform: uppercase; margin: 4px 0 2px;}}
h2 {{font-size: 9px; color: #5C6F66; text-transform: uppercase; border-bottom: 1px solid #D8DED9; padding-bottom: 3px; margin-top: 14px;}}
.bignum {{font-family: Courier, monospace; font-size: 20px; color: #0E7490;}}
.insufficient {{border: 1px dashed #B98A1F; color: #8A6A14; padding: 6px 10px; font-size: 8px; text-transform: uppercase;}}
a {{color: #0E7490;}}
ul {{margin: 6px 0; padding-left: 16px;}}
footer {{margin-top: 16px; border-top: 1px solid #D8DED9; padding-top: 6px; font-size: 7px; color: #5C6F66;}}
</style></head><body>
<header>
<div class="eyebrow">Macro-intelligence // Country Risk Desk</div>
<h1>Country Risk Desk - {html.escape(c_label)} - {html.escape(i_label)}</h1>
<div class="eyebrow">{t('generated', lang)} {html.escape(generated)} · {"Deterministic engine - documented thresholds" if lang == "en" else "Moteur déterministe - seuils documentés"}</div>
</header>
<h2>01 · {t('sec_constat', lang)}</h2>
<div class="bignum">{html.escape(big)}</div><p class="mono">{html.escape(deltas)}</p>
<h2>02 · {t('sec_risks', lang)}</h2>{risks}
<h2>03 · {t('sec_opps', lang)}</h2>{opps}
<h2>04 · {t('uncertainties', lang)}</h2>{uncer}
{proj}
<h2>{t('sec_sources', lang)}</h2><ul>{src_html}</ul>
<footer>{t('fact_rule', lang)} · {t('not_advice', lang)}</footer>
</body></html>"""
    buf = BytesIO()
    result = pisa.CreatePDF(doc, dest=buf, encoding="utf-8")
    if result.err:
        raise RuntimeError(f"PDF generation failed (pisa error {result.err})")
    return buf.getvalue()
