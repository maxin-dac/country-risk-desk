# -*- coding: utf-8 -*-
"""Country Risk Desk — desk de veille du risque souverain (Streamlit)."""
import datetime
import io

import streamlit as st

from src import analytics
from src import config
from src import dashboard
from src import ratings as rat
from src import version as ver
from src.alerts import compute_alerts, generate_outlook
from src.compare import line_chart, render_compare
from src.csv_loader import get_stats, load_csv
from src.i18n import COUNTRIES, RISK_ORDER, cname, iname, t
from src.ui_render import brief_sections, kpi_band_html
from src.ui_theme import app_footer, app_header, load_css, sidebar_about

try:
    from src.pdf_export import generate_pdf_bytes
except ImportError:
    generate_pdf_bytes = None

st.set_page_config(page_title="Country Risk Desk", page_icon=":globe_with_meridians:",
                   layout="wide", initial_sidebar_state="auto")
load_css()

DEFAULT_COUNTRY = "MAR"
DEFAULT_INDICATOR = "GDP growth"


@st.cache_data(show_spinner=False)
def get_df():
    return load_csv(config.CSV_PATH)


@st.cache_data(show_spinner=False)
def get_alerts(df):
    return compute_alerts(df)


def country_options(all_countries):
    curated = [c for c in COUNTRIES if c in all_countries]
    rest = sorted(set(all_countries) - set(curated), key=lambda c: (cname(c, "fr"), c))
    return curated + rest


def assemble_report(df, country, indicator, lang):
    stats = get_stats(df, country, indicator)
    if not stats.get("available"):
        return {"status": "error", "error": f"No data for {country} / {indicator}"}
    return {
        "status": "done_numeric",
        "title": f"Country Risk Desk - {country} - {indicator}",
        "country": country, "indicator": indicator, "lang": lang,
        "category": stats.get("category", ""),
        "stats": stats,
        "outlook": generate_outlook(stats),
        "limitations": [],
        "sources": [],
        "generated_at": datetime.date.today().isoformat(),
    }


def jump_to_brief(iso):
    st.session_state["country_sel"] = iso
    st.session_state["mode_sel"] = "brief"


def page_brief(df, lang):
    st.caption(t("brief_hint", lang))
    options = country_options(sorted(df.country.unique()))
    idx = options.index(DEFAULT_COUNTRY) if DEFAULT_COUNTRY in options else 0
    c1, c2 = st.columns([1.35, 1])
    with c1:
        country = st.selectbox(t("country", lang), options, index=idx,
                               format_func=lambda c: f"{cname(c, lang)} ({c})",
                               key="country_sel")
    avail = [i for i in RISK_ORDER
             if i in set(df[df.country == country].indicator.unique())]
    if st.session_state.get("indicator_sel") not in avail:
        st.session_state.pop("indicator_sel", None)
    idx_i = avail.index(DEFAULT_INDICATOR) if DEFAULT_INDICATOR in avail else 0
    with c2:
        indicator = st.selectbox(t("indicator", lang), avail, index=idx_i,
                                 format_func=lambda x: iname(x, lang),
                                 key="indicator_sel")

    st.markdown(rat.rating_card(country, lang), unsafe_allow_html=True)
    report = assemble_report(df, country, indicator, lang)
    if report.get("status") != "error":
        stats = report["stats"]
        sections = brief_sections(report, lang)
        st.markdown(f'<div class="brief {sections[0][0]}"><h3>{sections[0][1]}</h3>'
                    f'{sections[0][2]}</div>', unsafe_allow_html=True)
        st.plotly_chart(
            line_chart(df, indicator, [country], lang,
                       title=f"{iname(indicator, lang)} - {cname(country, lang)}"),
            width="stretch", config={"displayModeBar": False})
        analytics.render_scenario(df, country, indicator, stats, lang)
        for cls, title, body in sections[1:]:
            st.markdown(f'<div class="brief {cls}"><h3>{title}</h3>{body}</div>',
                        unsafe_allow_html=True)

        d1, d2, d3 = st.columns(3)
        with d1:
            if generate_pdf_bytes is not None:
                try:
                    st.download_button(
                        t("export", lang),
                        generate_pdf_bytes(report, lang),
                        f"brief_{country}_{indicator}.pdf".lower().replace(" ", "_"),
                        "application/pdf")
                except Exception as e:
                    st.warning(f"{t('pdf_fail', lang)}: {e}")
            else:
                st.caption("Export PDF indisponible (dépendance manquante)."
                           if lang == "fr"
                           else "PDF export unavailable (missing dependency).")
        with d2:
            series = df[(df.country == country) & (df.indicator == indicator)]
            st.download_button(
                "Download data (CSV)" if lang == "en"
                else "Télécharger les données (CSV)",
                series.to_csv(index=False),
                f"country_risk_{country}_{indicator}.csv".lower().replace(" ", "_"),
                "text/csv")
        with d3:
            series = df[(df.country == country) & (df.indicator == indicator)]
            _xb = io.BytesIO()
            series.to_excel(_xb, index=False)
            st.download_button(
                "Download data (Excel)" if lang == "en"
                else "Télécharger les données (Excel)",
                _xb.getvalue(),
                f"country_risk_{country}_{indicator}.xlsx".lower().replace(" ", "_"),
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    else:
        sections = brief_sections(report, lang)
        for cls, title, body in sections:
            st.markdown(f'<div class="brief {cls}"><h3>{title}</h3>{body}</div>',
                        unsafe_allow_html=True)


def page_compare(df, lang):
    allc = sorted(df.country.unique())
    options = country_options(allc)
    default = [c for c in ("MAR", "USA", "DEU") if c in allc]
    countries = st.multiselect(
        t("countries_sel", lang), options,
        default=default, max_selections=12,
        format_func=lambda c: f"{cname(c, lang)} ({c})")
    render_compare(df, countries, lang)


def page_dashboard(df, alerts, lang):
    fr = lang == "fr"
    with st.container(border=True, key="agencybar"):
        layer = st.segmented_control(
            t("agency", lang), ["S&P", "Moody's", "Fitch"],
            key="map_layer", default="S&P", label_visibility="collapsed") or "S&P"

    mcol, scol = st.columns([2.1, 1])
    with mcol:
        st.plotly_chart(dashboard.world_map_ratings(layer, lang), width="stretch",
                        config={"displayModeBar": False})
    with scol:
        st.markdown(f'<h4 style="margin-top:.2rem">{t("summary", lang)}</h4>',
                    unsafe_allow_html=True)
        g = dashboard.grade_summary(df, layer)
        st.markdown(kpi_band_html(g, lang), unsafe_allow_html=True)
        st.caption(
            f"Notations\u00a0: {layer}. Source\u00a0: Wikipedia, instantané du\u00a02026-09-01."
            if fr else
            f"Ratings\u00a0: {layer}. Source\u00a0: Wikipedia, snapshot 2026-09-01.")

    st.plotly_chart(dashboard.rating_distribution(layer, lang), width="stretch",
                    config={"displayModeBar": False})

    if alerts:
        st.markdown(f"#### {t('alerts_title', lang)}")
        st.caption(
            "Seuils indicatifs appliqués aux données officielles : le franchissement "
            "d'un seuil est une lecture factuelle, non un jugement sur le pays."
            if fr else
            "Indicative thresholds applied to official data: crossing a threshold is "
            "a factual reading, not a judgement on the country.")
        for a in alerts:
            label = a["fr"] if fr else a["en"]
            with st.expander(f"{label} · {len(a['hits'])}"):
                for start in range(0, len(a["hits"]), 4):
                    cols = st.columns(4)
                    for j, (iso, val) in enumerate(a["hits"][start:start + 4]):
                        cols[j].button(
                            f"{cname(iso, lang)} · {val:.1f}",
                            key=f"al_{a['id']}_{iso}",
                            on_click=jump_to_brief, args=(iso,))

    st.markdown(f"#### {t('divergences_title', lang)}")
    analytics.render_divergences(lang)


def main():
    df = get_df()
    today = datetime.date.today().isoformat()
    lang = st.session_state.get("lang_sel", "fr")

    with st.sidebar:
        st.markdown(sidebar_about(lang, ver.version_string()), unsafe_allow_html=True)

    st.markdown(app_header(lang, today, ver.version_string(),
                           df.country.nunique(),
                           len([i for i in RISK_ORDER if i in set(df.indicator)])),
                unsafe_allow_html=True)

    with st.container(border=True, key="navtoolbar"):
        nav1, nav2 = st.columns([2.6, 1], vertical_alignment="center")
        with nav1:
            mode = st.segmented_control(
                t("mode", lang), ["brief", "compare", "dashboard"],
                format_func=lambda m: t("mode_" + m, lang),
                key="mode_sel", default="brief", label_visibility="collapsed")
        with nav2:
            st.segmented_control(
                "Langue / Language", ["fr", "en"],
                format_func=lambda x: x.upper(),
                key="lang_sel", default="fr", label_visibility="collapsed")
    mode = mode or "brief"
    lang = st.session_state.get("lang_sel", "fr")

    alerts = get_alerts(df)

    if mode == "brief":
        page_brief(df, lang)
    elif mode == "compare":
        page_compare(df, lang)
    else:
        page_dashboard(df, alerts, lang)

    st.markdown(app_footer(lang, today), unsafe_allow_html=True)


main()
