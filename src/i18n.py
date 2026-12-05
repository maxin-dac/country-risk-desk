# -*- coding: utf-8 -*-
"""Internationalisation FR/EN : pays, indicateurs, libellés UI.

Source de vérité unique et consolidée (une seule définition par symbole) :
- COUNTRIES : noms prioritaires FR/EN (+ code Banque mondiale, région) ;
- INDICATORS : libellés d'indicateurs (clé CSV -> (en, fr)) ;
- STR : libellés d'interface (clé -> (en, fr)) ;
- RISK_ORDER : liste blanche ordonnée des indicateurs du cadre de risque,
  partagée par le brief, la comparaison et les exports ;
- PILLARS / PILLAR_ORDER : rattachement des indicateurs aux 4 piliers ;
- HIGHER_IS_WORSE : indicateurs dont une hausse est défavorable ;
- UNIT_FR / uname() : traduction des unités brutes du CSV.

Les unités affichées dans les titres de visuels vivent dans plot_theme.UNITS.
"""
import csv
import pathlib

# ISO3 (en, fr, world_bank_code, region)
COUNTRIES = {
    "VNM": ("Vietnam", "Vietnam", "VN", "East Asia & Pacific"),
    "BRA": ("Brazil", "Brésil", "BR", "Latin America & Caribbean"),
    "EGY": ("Egypt", "Égypte", "EG", "Middle East & North Africa"),
    "IND": ("India", "Inde", "IN", "South Asia"),
    "IDN": ("Indonesia", "Indonésie", "ID", "East Asia & Pacific"),
    "MEX": ("Mexico", "Mexique", "MX", "Latin America & Caribbean"),
    "TUR": ("Türkiye", "Turquie", "TR", "Europe & Central Asia"),
    "ZAF": ("South Africa", "Afrique du Sud", "ZA", "Sub-Saharan Africa"),
    "NGA": ("Nigeria", "Nigéria", "NG", "Sub-Saharan Africa"),
    "ARG": ("Argentina", "Argentine", "AR", "Latin America & Caribbean"),
    "CHL": ("Chile", "Chili", "CL", "Latin America & Caribbean"),
    "COL": ("Colombia", "Colombie", "CO", "Latin America & Caribbean"),
    "PER": ("Peru", "Pérou", "PE", "Latin America & Caribbean"),
    "POL": ("Poland", "Pologne", "PL", "Europe & Central Asia"),
    "THA": ("Thailand", "Thaïlande", "TH", "East Asia & Pacific"),
    "MYS": ("Malaysia", "Malaisie", "MY", "East Asia & Pacific"),
    "PHL": ("Philippines", "Philippines", "PH", "East Asia & Pacific"),
    "KEN": ("Kenya", "Kenya", "KE", "Sub-Saharan Africa"),
    "MAR": ("Morocco", "Maroc", "MA", "Middle East & North Africa"),
    "SAU": ("Saudi Arabia", "Arabie saoudite", "SA", "Middle East & North Africa"),
}

# Clé CSV -> (libellé EN, libellé FR)
INDICATORS = {
    # Externe & souverain
    "Reserves": ("Reserves (months of imports)", "Réserves (mois d'importations)"),
    "Current account": ("Current account (% GDP)", "Compte courant (% PIB)"),
    "External debt": ("External debt (% GNI)", "Dette externe (% RNB)"),
    "Debt service": ("Debt service (% of exports)", "Service de la dette (% des exports)"),
    # Macro-économique
    "GDP growth": ("GDP growth (%)", "Croissance du PIB (%)"),
    "Inflation": ("Inflation (%)", "Inflation (%)"),
    "Fiscal balance": ("Fiscal balance (% GDP)", "Solde budgétaire (% PIB)"),
    "Gen gov debt": ("General government debt (% GDP)", "Dette du gouvernement général (% PIB)"),
    "Gov debt": ("Government debt (% GDP)", "Dette publique (% PIB)"),
    "Unemployment": ("Unemployment (%)", "Chômage (%)"),
    "Interest rate": ("Interest rate", "Taux d'intérêt"),
    "Policy rate": ("Policy rate", "Taux directeur"),
    # Politique & institutionnel (WGI)
    "Political stability": ("Political stability", "Stabilité politique"),
    "Control of corruption": ("Control of corruption", "Maîtrise de la corruption"),
    "Rule of law": ("Rule of law (index)", "État de droit (indice)"),
    "Regulatory quality": ("Regulatory quality (index)", "Qualité réglementaire (indice)"),
    "Gov effectiveness": ("Government effectiveness", "Efficacité du gouvernement"),
    "Voice & accountability": ("Voice & accountability", "Expression et responsabilité"),
    # Social & structurel
    "Gini": ("Gini index", "Indice de Gini"),
    "Youth unemployment": ("Youth unemployment (%)", "Chômage des jeunes (%)"),
    "Dependency ratio": ("Dependency ratio", "Ratio de dépendance"),
    "Commodity dependence": ("Commodity dependence", "Dépendance aux matières premières"),
    # Autres indicateurs disponibles (hors cadre de risque)
    "CO2 per capita": ("CO2 per capita", "CO2 par habitant"),
    "Electricity access": ("Electricity access", "Accès à l'électricité"),
    "Women in workforce": ("Women in workforce", "Femmes en activité"),
}

# Libellés d'interface (en, fr)
STR = {
    "mode": ("Mode", "Mode"),
    "mode_brief": ("Country brief", "Brief pays"),
    "mode_compare": ("Compare", "Comparer"),
    "mode_dashboard": ("Dashboard", "Tableau de bord"),
    "brief_hint": ("Pick a country and an indicator: the brief assembles the published data, "
                   "threshold readings and IMF projections.",
                   "Choisissez un pays et un indicateur : le brief assemble les données publiées, "
                   "les lectures de seuils et les projections FMI."),
    "agency": ("Rating agency", "Agence de notation"),
    "map_title": ("World map of sovereign ratings", "Carte mondiale des notations souveraines"),
    "summary": ("Summary", "Synthèse"),
    "divergences_title": ("Cross-agency reading - S&P / Moody's / Fitch divergences",
                          "Lecture croisée des agences - divergences S&P / Moody's / Fitch"),
    "params": ("Parameters", "Paramètres"),
    "country": ("Country", "Pays"),
    "indicator": ("Indicator", "Indicateur"),
    "countries_sel": ("Countries (max 12)", "Pays (12 max)"),
    "compare_hint": ("Select at least two countries to compare.",
                     "Sélectionnez au moins deux pays à comparer."),
    "compare_latest": ("Latest values", "Dernières valeurs"),
    "compare_map": ("Positioning: growth vs inflation",
                    "Positionnement : croissance vs inflation"),
    "axis_growth": ("GDP growth (%)", "Croissance du PIB (%)"),
    "axis_inflation": ("Inflation (%)", "Inflation (%)"),
    "alerts_title": ("Reference threshold monitor", "Suivi des seuils de référence"),
    "sec_constat": ("Key figures", "Constat chiffré"),
    "sec_context": ("Context", "Contexte"),
    "sec_risks": ("12-month risks", "Risques à 12 mois"),
    "sec_opps": ("12-month opportunities", "Opportunités à 12 mois"),
    "sec_proj": ("IMF projections (WEO 2027-2031)", "Projections FMI (WEO 2027-2031)"),
    "sec_sources": ("Cited sources", "Sources citées"),
    "sec_limits": ("Limits", "Limites"),
    "sec_rating": ("Sovereign ratings", "Notation souveraine"),
    "insufficient": ("Insufficient information - no verified source available",
                     "Information insuffisante - aucune source vérifiée disponible"),
    "no_sources": ("No verified web source", "Aucune source web vérifiée"),
    "export": ("Export brief (PDF)", "Exporter le brief (PDF)"),
    "pdf_fail": ("PDF export failed", "Échec de l'export PDF"),
    "d3": ("over 3 months", "sur 3 mois"),
    "d12": ("over 12 months", "sur 12 mois"),
    "reg_median": ("Regional median", "Médiane régionale"),
    "pos_above": ("above regional median", "au-dessus de la médiane régionale"),
    "pos_below": ("below regional median", "sous la médiane régionale"),
    "pos_near": ("near the median", "proche de la médiane"),
    "confidence": ("Confidence", "Confiance"),
    "generated": ("Generated on", "Généré le"),
    "fact_rule": ("No claim without verified evidence",
                  "Aucune affirmation sans preuve vérifiée"),
    "not_advice": ("Not investment advice", "Ne constitue pas un conseil en investissement"),
    "uncertainties": ("Uncertainties", "Incertitudes"),
    "error": ("Error", "Erreur"),
    "metric_rated": ("Rated countries", "Pays notés"),
    "metric_ig": ("Investment grade", "Qualité d'investissement"),
    "metric_spec": ("Speculative grade", "Catégorie spéculative"),
    "metric_def": ("Default / withdrawn", "Défaut / retiré"),
    "metric_unrated": ("Not rated", "Non notés"),
}

# Cadre de risque : liste blanche ordonnée (brief, comparaison, exports)
RISK_ORDER = [
    # Externe & souverain
    "Reserves", "Current account", "External debt", "Debt service",
    # Macro-économique
    "GDP growth", "Inflation", "Fiscal balance", "Gen gov debt", "Unemployment",
    # Politique & institutionnel
    "Political stability", "Control of corruption", "Rule of law", "Regulatory quality",
    # Social & structurel
    "Gini", "Youth unemployment", "Dependency ratio", "Commodity dependence",
]

PILLAR_ORDER = ["External & sovereign", "Macroeconomic",
                "Political & institutional", "Social & structural"]

PILLARS = {
    "Reserves": ("External & sovereign", "Externe & souverain"),
    "Current account": ("External & sovereign", "Externe & souverain"),
    "External debt": ("External & sovereign", "Externe & souverain"),
    "Debt service": ("External & sovereign", "Externe & souverain"),
    "GDP growth": ("Macroeconomic", "Macro-économique"),
    "Inflation": ("Macroeconomic", "Macro-économique"),
    "Fiscal balance": ("Macroeconomic", "Macro-économique"),
    "Gen gov debt": ("Macroeconomic", "Macro-économique"),
    "Unemployment": ("Macroeconomic", "Macro-économique"),
    "Political stability": ("Political & institutional", "Politique & institutionnel"),
    "Control of corruption": ("Political & institutional", "Politique & institutionnel"),
    "Rule of law": ("Political & institutional", "Politique & institutionnel"),
    "Regulatory quality": ("Political & institutional", "Politique & institutionnel"),
    "Gini": ("Social & structural", "Social & structurel"),
    "Youth unemployment": ("Social & structural", "Social & structurel"),
    "Dependency ratio": ("Social & structural", "Social & structurel"),
    "Commodity dependence": ("Social & structural", "Social & structurel"),
}

# Indicateurs dont une hausse de valeur est défavorable
HIGHER_IS_WORSE = {
    "Inflation", "Gini", "Gov debt", "External debt", "Dependency ratio",
    "Debt service", "Youth unemployment", "Gen gov debt",
    "Commodity dependence", "Unemployment",
}

# Unités brutes du CSV -> libellé FR
UNIT_FR = {
    "months": "mois",
    "months of imports": "mois d'importations",
    "% GDP": "% PIB",
    "% GNI": "% RNB",
    "% exports": "% exports",
    "% Exports": "% exports",
    "%": "%",
    "index": "indice",
    "USD": "USD",
    "t GHG/cap": "t GES/hab",
}


def t(key, lang="en"):
    """Libellé d'interface dans la langue demandée."""
    return STR[key][1 if lang == "fr" else 0]


def uname(unit, lang):
    """Unité brute du CSV traduite en FR si possible."""
    u = unit or ""
    return UNIT_FR.get(u, u) if lang == "fr" else u


def iname(key, lang="en"):
    """Libellé d'indicateur (retourne la clé telle quelle si inconnue)."""
    v = INDICATORS.get(key)
    if v is None:
        return key
    return v[1 if lang == "fr" else 0]


def cname(iso3, lang="en"):
    """Nom de pays : table prioritaire, puis babel/pycountry, puis countries.csv."""
    if iso3 in COUNTRIES:
        return COUNTRIES[iso3][1 if lang == "fr" else 0]
    return _country_names(lang).get(iso3) or _country_names("en").get(iso3, iso3)


_COUNTRY_CACHE = {}


def _country_names(lang="en"):
    global _COUNTRY_CACHE
    if lang in _COUNTRY_CACHE:
        return _COUNTRY_CACHE[lang]
    names = {}
    try:
        from babel import Locale
        import pycountry
        terr = Locale("fr" if lang == "fr" else "en").territories
        for c in pycountry.countries:
            if c.alpha_2 in terr:
                names[c.alpha_3] = terr[c.alpha_2]
    except (ImportError, AttributeError, ValueError, OSError):
        pass
    p = pathlib.Path(__file__).resolve().parent.parent / "data" / "countries.csv"
    try:
        with open(p, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                iso = (row.get("iso3") or "").strip()
                if iso:
                    names.setdefault(iso, (row.get("name_en") or iso).strip())
    except (OSError, IOError, UnicodeDecodeError, ValueError):
        pass
    _COUNTRY_CACHE[lang] = names
    return names
