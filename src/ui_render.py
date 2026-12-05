# -*- coding: utf-8 -*-
"""Rendu HTML des sections du brief pays et formatage des statistiques."""
import html

from src.i18n import HIGHER_IS_WORSE, t, uname
from src.projections import projections_html


def _delta_span(d, worse, period):
    if abs(d) <= 0.05:
        cls = "d-flat"
    elif (d > 0) == worse:
        cls = "d-bad"
    else:
        cls = "d-good"
    arrow = "\u25b2" if d > 0 else "\u25bc" if d < 0 else "\u25c6"
    return (f'<span class="dp {cls}">{arrow} {d:+.1f}% {period}</span>')


def fmt_stats(s, lang):
    if not s.get("available"):
        return t("insufficient", lang), ""
    unit = uname(s.get("unit", ""), lang)
    big = (f"{s['latest_value']:.2f} {unit}"
           f"<small>({s['latest_date']})</small>")
    worse = s.get("indicator") in HIGHER_IS_WORSE
    parts = []
    if s.get("change_3m_pct") is not None:
        parts.append(_delta_span(s["change_3m_pct"], worse, t("d3", lang)))
    if s.get("change_12m_pct") is not None:
        parts.append(_delta_span(s["change_12m_pct"], worse, t("d12", lang)))
    if s.get("regional_median") is not None:
        parts.append(
            f'<span class="dp">{t("reg_median", lang)}: {s["regional_median"]:.2f} {unit} - '
            f'{t("pos_" + s["regional_position"], lang)}</span>')
    tr = s.get("trend_5y_norm")
    if tr is not None:
        if abs(tr) < 0.02:
            lab = "stable"
        elif (tr > 0) == worse:
            lab = "en détérioration" if lang == "fr" else "deteriorating"
        else:
            lab = "en amélioration" if lang == "fr" else "improving"
        trend_lab = ("Tendance 5 ans : " if lang == "fr" else "5-yr trend: ") + lab
        parts.append(f'<span class="dp">{trend_lab}</span>')
    return big, "".join(parts)


def evidence_html(items, lang, kind="", empty_msg=None):
    if not items:
        return f'<div class="insufficient">{empty_msg or t("insufficient", lang)}</div>'
    out = []
    for it in items:
        if isinstance(it, str):
            out.append(f'<p class="kv">{html.escape(it)}</p>')
            continue
        if "text_en" in it and "text_fr" in it:
            text = html.escape(it["text_fr"] if lang == "fr" else it["text_en"])
            rule_tag = f'<span class="chip {kind}">{html.escape(it.get("rule_id", ""))}</span>'
            out.append(f'<p class="kv {kind}">{rule_tag}{text}</p>')
        else:
            ids = html.escape(", ".join(e.get("source_id", "") for e in it.get("evidence", [])))
            text = html.escape(str(it.get("text", "")))
            out.append(f'<p class="kv"><span class="chip">{ids}</span>{text}</p>')
    return "".join(out)


def kpi_band_html(g, lang):
    items = [
        ("", t("metric_rated", lang), g["rated"]),
        ("ig", t("metric_ig", lang), g["ig"]),
        ("spec", t("metric_spec", lang), g["spec"]),
        ("def kpi--sec", t("metric_def", lang), g["def"]),
        ("un kpi--sec", t("metric_unrated", lang), g["unrated"]),
    ]
    tiles = "".join(
        f'<div class="kpi {cls}"><span class="k">{html.escape(str(label))}</span>'
        f'<span class="v">{value}</span></div>'
        for cls, label, value in items)
    return f'<div class="kpis">{tiles}</div>'


def brief_sections(r, lang):
    if r.get("status") == "error":
        body = (f'<div class="insufficient">{t("error", lang)} - '
                f'{html.escape(str(r.get("error", "")))}</div>')
        return [("error", t("error", lang), body)]
    out = r.get("outlook", {})
    big, deltas = fmt_stats(r.get("stats", {}), lang)
    st_ = r.get("stats") or {}
    proj_html = projections_html(
        r.get("country", ""), r.get("indicator", ""), lang,
        change_12m=st_.get("change_12m_pct"),
        unit=st_.get("unit", ""))

    sections = [
        ("data", t("sec_constat", lang),
         f'<div class="statgrid"><div class="bignum">{big}</div>'
         f'<div class="deltaline">{deltas}</div></div>'),
    ]
    if out.get("risks"):
        body = evidence_html(
            out.get("risks", []), lang, "risk",
            empty_msg=("No risk signal triggered for this indicator (thresholds not crossed)."
                       if lang == "en" else
                       "Aucun signal de risque déclenché pour cet indicateur (seuils non franchis)."))
        sections.append(("risk", t("sec_risks", lang), body))
    if out.get("opportunities"):
        body = evidence_html(
            out.get("opportunities", []), lang, "opp",
            empty_msg=("No opportunity signal triggered for this indicator (thresholds not crossed)."
                       if lang == "en" else
                       "Aucune opportunité détectée pour cet indicateur (seuils non franchis)."))
        sections.append(("opp", t("sec_opps", lang), body))
    sections.append(("proj", t("sec_proj", lang), proj_html))
    return [(cls, f"{i:02d} · {title}", body)
            for i, (cls, title, body) in enumerate(sections, 1)]
