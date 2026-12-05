# API interne - Country Risk Desk

Reference generee automatiquement : `python scripts/build_docs.py`.

## `src.config`
### `env(key, default=None)`

_Pas de docstring._


## `src.csv_loader`

Chargement et statistiques des series macro (CSV unique).

Fonctions publiques:
    load_csv(path): DataFrame valide et type (date, valeur, codes).
    get_stats(df, country, indicator): derniere valeur (+date), variations
        3/12 mois, mediane regionale, position relative, tendance 5 ans.
    format_stats(stats): serialization texte (logs, exports).

### `format_stats(st_)`

Serialiser les statistiques en texte lisible (logs, exports).

### `get_stats(df, country, indicator)`

Statistiques du couple pays/indicateur.

Returns:
    dict: latest_value/latest_date, change_3m_pct, change_12m_pct,
    regional_median, regional_position, trend_5y_norm (pente 5 ans
    normalisee par la mediane), unit_display.

### `load_csv(path)`

Lire le CSV macro, valider les colonnes requises, typer date/valeur.


## `src.alerts`

Moteur d'alertes : règles de seuils déterministes + génération de risques/opportunités.

### `compute_alerts(df)`

Bandeau d'alertes global — version défensive (ne plante jamais).

### `generate_outlook(stats)`

_Pas de docstring._


## `src.projections`

Projections FMI (WEO 2027-2031) : lecture de trajectoire + détection de divergence.

### `get_series(country, indicator)`

_Pas de docstring._

### `projections_html(country, indicator, lang, change_12m=None, unit='')`

_Pas de docstring._

### `reading_text(series, indicator, lang, change_12m=None, unit='')`

Phrase de lecture (et divergence éventuelle) à partir des valeurs projetées.

Partagée entre le rendu HTML du brief et l'export PDF.


## `src.dashboard`

Vue globale : notations souveraines (données factuelles des agences).

### `grade_summary(df, layer)`

_Pas de docstring._

### `rating_distribution(layer, lang)`

_Pas de docstring._

### `world_map_ratings(layer, lang)`

_Pas de docstring._


## `src.compare`

Mode comparaison - graphiques Plotly et tableau croisé.

### `latest_pivot(df, countries, lang, latest=None)`

_Pas de docstring._

### `latest_table_html(piv)`

_Pas de docstring._

### `line_chart(df, indicator, countries, lang, title=None)`

_Pas de docstring._

### `positioning_scatter(df, countries, lang, latest=None)`

_Pas de docstring._

### `render_compare(df, countries, lang)`

_Pas de docstring._


## `src.analytics`

Analyses avancées, déterministes et factuelles :
1. Analyse de scénarios : what-if sur les règles de seuils (brief pays).
2. Lecture croisée : divergences S&P / Moody's / Fitch (vue globale).
Aucun score agrégé : uniquement des règles documentées et des données publiées.

### `render_divergences(lang)`

_Pas de docstring._

### `render_scenario(df, country, indicator, stats, lang)`

_Pas de docstring._


## `src.ratings`

Notation souveraine : S&P / Moody's / Fitch (données publiées, CSV par agence).
Aucun calcul : chaque tuile affiche note + perspective + date telles que publiées.

### `country_rating(iso)`

_Pas de docstring._

### `country_ratings(iso)`

_Pas de docstring._

### `load()`

_Pas de docstring._

### `rating_card(iso, lang)`

_Pas de docstring._


## `src.plot_theme`

Thème centralisé des graphiques Plotly (fond clair, unités dans le titre).

### `apply_theme(fig, title='', unit=None, y_indicator=None, showlegend=False)`

_Pas de docstring._

### `unit_suffix(indicator, lang='en')`

_Pas de docstring._


## `src.i18n`

Internationalisation FR/EN : pays, indicateurs, libellés UI.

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

### `cname(iso3, lang='en')`

Nom de pays : table prioritaire, puis babel/pycountry, puis countries.csv.

### `iname(key, lang='en')`

Libellé d'indicateur (retourne la clé telle quelle si inconnue).

### `t(key, lang='en')`

Libellé d'interface dans la langue demandée.

### `uname(unit, lang)`

Unité brute du CSV traduite en FR si possible.


## `src.ui_render`

Rendu HTML des sections du brief pays et formatage des statistiques.

### `brief_sections(r, lang)`

_Pas de docstring._

### `evidence_html(items, lang, kind='', empty_msg=None)`

_Pas de docstring._

### `fmt_stats(s, lang)`

_Pas de docstring._


## `src.ui_theme`

Composants d'interface : chargement du thème, header, sidebar, footer.

### `app_footer(lang, today)`

_Pas de docstring._

### `app_header(lang, today, version_str, n_countries, n_indicators)`

_Pas de docstring._

### `load_css()`

_Pas de docstring._

### `sidebar_about(lang, version_str)`

_Pas de docstring._


## `src.pdf_export`

Export PDF bilingue du brief pays (xhtml2pdf).

Aligné sur le modèle de données déterministe actuel :
stats (csv_loader), outlook (alerts), projections FMI, notations souveraines.

### `generate_pdf_bytes(r, lang='en')`

Rend le brief en PDF (bytes). r est le rapport produit par assemble_report.


## `src.version`

Version sémantique du projet (source de vérité unique via pyproject.toml).

### `get_build_info() -> tuple[str, str]`

Récupère le commit hash (court) et la date du commit.

Tente dans l'ordre:
1. Commande Git directe (local / dev avec .git)
2. Fichier _build_info.json (généré lors des CI/CD)
3. Variables d'environnement (GITHUB_SHA / STREAMLIT_GIT_COMMIT)

### `get_project_version() -> str`

Extrait la version depuis pyproject.toml s'il existe, sinon utilise __version__.

### `version_string() -> str`

Retourne la chaîne formatée de la version (ex: v0.7.1 (2cc4ceb) · 2026-09-25).

