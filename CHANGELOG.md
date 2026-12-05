## [2.2.0] - Finition visuelle : graphiques, notations et densité d'information

### Changed

* **Graphiques Plotly repensés** : barre d'outils (modebar) masquée sur tous les
  graphiques, courbes épaissies et lissées (spline) avec aire en dégradé sous la
  série unique du brief, marqueurs cerclés de blanc, survol unifié stylé (carte
  blanche, lignes de repère), histogramme des notations coloré par zone de grade
  (investissement / spéculatif / défaut) et carte choroplèthe redessinée (dégradé
  de risque dédié, frontières blanches, légende élargie).
* **Tuiles de notation enrichies** : chaque tuile affiche désormais une barre de
  position sur l'échelle AAA→D (dégradé vert-ambre-rouge avec marqueur) et une
  pastille de classification de marché (Investissement / Spéculatif / Défaut),
  la perspective et la classification étant regroupées sur une même ligne.
* **Barre d'outils de navigation unifiée** : les sélecteurs de section et de
  langue partagent une carte blanche commune (conteneur `st.container` à clé
  `navtoolbar`) ; le sélecteur d'agence du tableau de bord bénéficie du même
  traitement (`agencybar`). Segments en piste grise avec pilule active en
  dégradé navy.
* **Bande KPI du tableau de bord** : les cinq métriques de synthèse remplacent
  les `st.metric` empilés par une colonne de tuiles à liseré sémantique
  (bleu/vert/ambre/rouge/gris), les métriques secondaires (défaut, non notés)
  étant volontairement compactées.
* **Bandeau de signaux de la comparaison** : le décompte par pays s'affiche en
  pastilles codées par sévérité (0 = vert, 1-2 = ambre, 3+ = rouge) dans une
  carte à liseré d'alerte.
* **Carte « Constat chiffré » recomposée** : chiffre clé en dégradé navy-bleu
  et indicateurs de contexte en pilules, sur deux colonnes.
* **Pilules de couverture avec icônes** (globes, graphique, bouclier) et badge
  d'en-tête horodaté (« Consulté le » / « Version ») pour lever l'ambiguïté
  entre date de consultation et dates des sources.
* **Sidebar enrichie** : en-têtes de section à liseré doré, version en pastille
  et légende de l'échelle de notation (barre dégradée AAA→D) en pied de panneau.
* **Sparkline des projections FMI** : aire en dégradé, points cerclés et
  dernier point mis en évidence.
* **Palette des séries réordonnée** (or et teal en tête) et courbes de
  comparaison épaissies (2,8 px).
* **Captures d'écran régénérées** (`assets/overview.jpeg`, `assets/aperçu.jpeg`).

### Fixed

* **Robustesse de l'export PDF** : l'import de `xhtml2pdf` est désormais
  défensif — une dépendance manquante désactive l'export PDF au lieu de faire
  planter toute l'application.
* **Bouton de réouverture de la sidebar** : le sélecteur couvre également le
  nouveau sélecteur de test Streamlit (`stExpandSidebarButton`) en plus de
  l'ancien (`stSidebarCollapsedControl`), cycle repli/dépli vérifié.
* **Césure de la ligne source des notations** : espaces insécables autour de
  la date d'instantané.

## [2.1.0] - Design system institutionnel & police système

### Changed

* **Direction visuelle enrichie** : le thème éditorial papier, jugé trop minimaliste,
  laisse place à un design system institutionnel navy/or : sidebar en dégradé navy,
  bannière d'en-tête dégradée avec badge globe doré et halo lumineux, couverture en
  pilules, cartes à liserés colorés par type (données, risques, opportunités,
  projections, notations), tuiles de notation à liseré or avec pilules de perspective,
  boutons d'export primaires en dégradé bleu, footer en bandeau navy avec liens sociaux
  en pilules. Le contenu, la structure et le positionnement des menus restent inchangés.
* **Police système par défaut sur l'ensemble du site** : suppression de l'import Google
  Fonts (Inter, Source Serif 4, IBM Plex Mono) ; tous les textes — interface, titres,
  étiquettes, graphiques Plotly et PDF — utilisent la pile de polices par défaut du
  navigateur. Zéro requête vers un tiers, rendu typographique natif.
* **Palette graphique alignée** (`plot_theme`) : encre/grille froides, bleu
  institutionnel dominant, série catégorielle de 12 couleurs réordonnée, sparkline des
  projections FMI et histogramme des notations raccordés au design system ; la barre
  d'outils Plotly (modebar) est intégrée dans une pilule blanche discrète.
* **Captures d'écran régénérées** (`assets/overview.jpeg`, `assets/aperçu.jpeg`).

### Fixed

* **libellés sombres sur fonds bleus** : le paragraphe interne des boutons Streamlit
  (segments actifs, boutons de téléchargement, en-têtes d'expander) écrasait la couleur
  héritée — `color: inherit` rétablit le blanc sur les fonds primaires.
* **contraste du contrôle de repli de la sidebar** : le bouton de repli est stylé en
  verre clair sur le fond navy et reste systématiquement visible ; le bouton de
  réouverture (`stExpandSidebarButton`) n'est jamais masqué (cycle repli/dépli
  vérifié).
* **lisibilité de la ligne source des notations** (gris trop clair assombri).

## [2.0.0] - Refonte complète de l'interface

### Changed

* **Direction visuelle** : abandon du thème sombre « terminal » au profit d'un thème clair
  éditorial (papier, serif de titre, filets doubles) — style rapport d'agence / presse
  financière, lisible par un public non spécialiste.
* **Navigation principale déplacée dans la zone de contenu** : sélecteur de section
  (Brief pays / Comparer / Tableau de bord) et bascule de langue FR/EN en tête de page.
  Plus aucune fonctionnalité ne dépend de la sidebar : la replier ne retire aucun
  contrôle, ce qui élimine définitivement le risque de « sidebar perdue ».
* **Contrôles contextuels inline** : pays/indicateur dans le brief, sélection multiple
  dans la comparaison, agence dans la vue globale — chaque réglage vit à côté du
  contenu qu'il pilote.
* **Sidebar simplifiée** : bloc « À propos », sources de données, version. Aucun style
  CSS n'agit sur les contrôles natifs de repli (stToolbar / stExpandSidebarButton) :
  le repli/dépli est celui de Streamlit, sans contournement.
* **Code** : `ui_render` expose `brief_sections()` (fin du découpage par recherche de
  chaîne), `ui_theme` expose `load_css() / app_header() / sidebar_about() / app_footer()`,
  `plot_theme` devient la référence unique des couleurs (palette éditoriale, thème clair).
* **Sélecteur pays** : pays couverts par la table bilingue en tête de liste, défaut
  Maroc (MAR) au lieu du premier code ISO alphabétique ; indicateur par défaut :
  croissance du PIB.
* **Pied de page** : avertissement d'usage, sources, réseaux, copyright.

## [1.3.0] - Refonte de l'interface & correctif sidebar

### Bug Fixes

* **sidebar piégée (critique)** : le thème masquait entièrement `<header>` Streamlit — or le bouton qui
  ré-ouvre la sidebar réduite (`stExpandSidebarButton`) vit dans ce header. Une fois la sidebar masquée,
  il devenait impossible de la rouvrir. Le header n'est plus masqué : seuls le menu, le footer, la toolbar
  et l'indicateur de statut le sont, et le bouton de ré-ouverture est forcé visible et stylé.
* **doublon d'unité dans les titres de graphiques** : « Réserves (mois d'importations) (mois
  d'importations) » — `apply_theme` n'ajoute plus l'unité si le libellé la contient déjà.
* **libellés de l'échelle de la carte rognés** : marge droite suffisante pour la barre de couleur.
* **valeur de sélecteur tronquée sans ellipse** : `text-overflow: ellipsis` sur les selects.
* **libellé « Mode » dupliqué** dans la sidebar (en-tête + label du widget).

### UI/UX — refonte totale

* **Design system réécrit** (`assets/theme.css`, réorganisation en 10 sections, suppression des ~15
  couches de patches dupliqués et du CSS mort `.alerts-red-flag` / `.chart-solid-flag`) : palette affine,
  fond allégé (suppression du bruit + grille), hiérarchie typographique resserrée.
* **Thème de base Streamlit sombre** (`.streamlit/config.toml`) : les composants internes (menus déroulants,
  sliders, boutons radio) héritent enfin d'un fond sombre cohérent avec le CSS custom.
* **Sidebar repensée** : bloc marque (globe + COUNTRY RISK DESK + version) en tête, navigation verticale
  par icônes (▤ brief pays · ⇄ comparer · ▦ tableau de bord) avec état sélectionné, contrôles contextuels
  par mode, pied social GitHub/LinkedIn.
* **Masthead compact** : titre raisonnable (1,55 rem au lieu de 3,2–4,2 rem), chips méta à droite,
  couverture en gras, ticker des pays plus lisible — la zone utile gagne ~40 % de hauteur.
* **Navigation** : radios horizontaux en pastilles segmentées (agences de notation), métriques en cartes,
  graphiques et tableaux en cartes unifiées, focus states et transitions affinés.
* **Responsive** : masthead, tuiles de notation et marges adaptés aux écrans étroits.

## [1.2.1] - Révision de code (revue externe)

### Bug Fixes

* **crash** : l'analyse de scénarios plantait (exception StreamlitAPIException) pour les séries constantes
  (ex. Bélize + Gini, Érythrée + Réserves) — le slider exige min < max, un message informative s'affiche désormais.
* **PDF export** : sections risques/opportunités vides et incertitudes rendues en repr dict ; le brief PDF est
  réécrit (constat, risques, opportunités, incertitudes, projections FMI, sources réelles, date de génération).
* **légendes des graphiques de comparaison** : `apply_theme` écrasait `showlegend=True` — les 12 pays
  n'étaient plus identifiables par la couleur.
* **histogramme des notations** : barres désalignées des repères (bins flottants) — un bar = un cran,
  bins alignés sur les entiers ; libellés d'échelle par agence (Aaa/Aa3/… pour Moody's).
* **secrets.toml** : TOML invalide (valeurs non quotées) → « Failed to load secrets » à chaque démarrage.
* **chemins de données** : résolus contre la racine du projet, plus contre le répertoire de lancement.
* **fetch_risk_extras.py** : si l'API World Bank échouait, les indicateurs existants étaient supprimés du CSV.
* **CI** : `pytest -q || true` masquait les échecs de tests ; suppression du script mort `generate_library.py`
  (importait `src.graph` inexistant).
* **données** : agrégats régionaux (EAP, ECA, LAC…) filtrés (217 pays, aligné sur countries.csv) ;
  `Rule of law` et `Regulatory quality` régénérés depuis WGI.xlsx (16 indicateurs du cadre présents).

### UI/UX / i18n

* Accents français restaurés dans toute l'interface (tableau de bord, scénarios, projections, règles d'alertes,
  libellés d'indicateurs « Ratio de dépendance », « Dépendance aux matières premières »…).
* Métriques du dashboard traduites (« Qualité d'investissement », « Catégorie spéculative »).
* Unités traduites dans le brief (« 5,82 mois » au lieu de « 5.82 months »), dates de notation en français
  (« 24 mars 2025 »), pluriel corrigé (« 1 signal »).
* Masthead : « 8 agencies » corrigé en « S&P / Moody's / Fitch » ; bandeau des pays étendu à la couverture réelle.
* Ordre des agences homogénéisé (S&P, Moody's, Fitch) ; axes du nuage croissance × inflation libellés ;
  points marqués sur les courbes ; boutons d'alerte avec 1 décimale ; exports PDF/CSV/Excel sur une seule ligne.
* `streamlit>=1.46` requis (paramètre `width="stretch"`).

## [0.8.1](https://github.com/maxin-dac/country-risk-desk/compare/v0.8.0...v0.8.1) (2026-09-25)


### Bug Fixes

* resolve console unicode encoding in update_build_info ([8a10bb6](https://github.com/maxin-dac/country-risk-desk/commit/8a10bb6d2ec87e98a8d22d816c13f3fcef38cf20))

## [0.8.0](https://github.com/maxin-dac/country-risk-desk/compare/v1.1.0...v0.8.0) (2026-09-25)


### Features

* implement build info update and versioning logic ([ea3393e](https://github.com/maxin-dac/country-risk-desk/commit/ea3393ef01ed9c9a525c581f4bc472b21a4ecc84))

## [1.1.0](https://github.com/maxin-dac/country-risk-desk/compare/v0.6.0...v1.1.0) (2026-09-25)


### Features

* display version information in the sidebar ([1da159e](https://github.com/maxin-dac/country-risk-desk/commit/1da159eb7025cbb4c5b682c5264ea738357de5e4))


### Bug Fixes

* update docs to reflect Twin reporting ([2cc4ceb](https://github.com/maxin-dac/country-risk-desk/commit/2cc4ceba621d21f2853f3207036d41f97e5f0388))

## [0.6.0](https://github.com/maxin-dac/country-risk-desk/compare/v0.5.1...v0.6.0) (2026-09-25)


### Features

* Enhance Power BI export script with new signal rules and rating color functionality ([f6c7afd](https://github.com/maxin-dac/country-risk-desk/commit/f6c7afde50cbceb5a78dfe896d4f07eda9092ef4))

## [0.5.1](https://github.com/maxin-dac/country-risk-desk/compare/v0.5.0...v0.5.1) (2026-09-13)


### Bug Fixes

* correct code block formatting in README files ([3b71856](https://github.com/maxin-dac/country-risk-desk/commit/3b7185608379d5be20dc52b72e8bb8c1e92011f3))

## [0.5.0](https://github.com/maxin-dac/country-risk-desk/compare/v0.4.0...v0.5.0) (2026-09-09)


### Features

* document Power BI page structure and implement supporting DAX measures ([5f40c58](https://github.com/maxin-dac/country-risk-desk/commit/5f40c58af19905f33851c61e5d3bd34c69c614ce))

## [0.4.0](https://github.com/maxin-dac/country-risk-desk/compare/v0.3.0...v0.4.0) (2026-09-09)


### Features

* implement DAX measures and documentation for country risk analysis in Power BI ([ad36e80](https://github.com/maxin-dac/country-risk-desk/commit/ad36e802d536de4afca234623f26876ac324e653))

## [0.3.0](https://github.com/maxin-dac/country-risk-desk/compare/v0.2.0...v0.3.0) (2026-09-09)


### Features

* initialize PowerBI data directory with dimension and fact schemas and add export script ([68999f1](https://github.com/maxin-dac/country-risk-desk/commit/68999f18b26d3d9eea6863fd99483ad43284a32e))

## [0.2.0](https://github.com/maxin-dac/country-risk-desk/compare/v1.0.0...v0.2.0) (2026-09-08)


### Features

* setup auto versioning & app version display ([687a4cb](https://github.com/maxin-dac/country-risk-desk/commit/687a4cbeda880a21b23bc7fee8bc881206cb998c))

## [1.0.0](https://github.com/maxin-dac/country-risk-desk/compare/a04345b6a15d7c087c92569654ca83372477ae1a...v1.0.0) (2026-09-03)


### Features

* add agency rating visualization layers and consensus comparison chart to dashboard ([1a472d6](https://github.com/maxin-dac/country-risk-desk/commit/1a472d6db64e5c5a3adf69e091b7a1d4783ef18d))
* add automated data refresh workflow and implement comparison module with data visualization tools ([bf0ce55](https://github.com/maxin-dac/country-risk-desk/commit/bf0ce55aa5f8ab778037bd5cf8878c8d9f82a29e))
* add automated monthly data refresh workflow and validation scripts ([4823d36](https://github.com/maxin-dac/country-risk-desk/commit/4823d36b93e901b498e2742cc26691166b5651f9))
* add external debt indicator; indicator translations ([37569f7](https://github.com/maxin-dac/country-risk-desk/commit/37569f74603378af39516f6547fa5f9b7ebd5cd3))
* add i18n localization support and deterministic threshold alert logic ([6f6026a](https://github.com/maxin-dac/country-risk-desk/commit/6f6026af306628474f337aa4025685edcfb7a61b))
* add internationalization module, UI renderer, and unit tests for alert rules ([81b9fb9](https://github.com/maxin-dac/country-risk-desk/commit/81b9fb935d570fbcf7c9fd05b68116e3f79d6126))
* add overview image asset for country risk desk dashboard ([76bb832](https://github.com/maxin-dac/country-risk-desk/commit/76bb832d50d531eba3728d1f8791c47cfb0335e6))
* add render.yml configuration for streamlit application deployment ([dcffc3c](https://github.com/maxin-dac/country-risk-desk/commit/dcffc3c8f2142332b352a0178fd7c56e59cc5e9b))
* add scenario analysis functionality, refresh macro indicator data, and introduce internal modules for alerts and localization. ([b790058](https://github.com/maxin-dac/country-risk-desk/commit/b79005829fa043b1f2681170b9f7764144748689))
* add sovereign credit rating integration with Wikipedia scraper and UI rendering components ([7b2062a](https://github.com/maxin-dac/country-risk-desk/commit/7b2062ad02307d50084c4e1cec17c58cf49f2905))
* add ui_theme module to handle external CSS loading and masthead generation ([03fb1f8](https://github.com/maxin-dac/country-risk-desk/commit/03fb1f804aea60d3fbbc53e22a848f007ee015e7))
* add World Bank API data acquisition script for macroeconomic indicators ([b024eb8](https://github.com/maxin-dac/country-risk-desk/commit/b024eb86e9e66a987b9c1e1649e3808df64e1190))
* complete risk data layer - IMF WEO projections, WGI governance 2024, computed debt service, aggregate country scoring ([70c3941](https://github.com/maxin-dac/country-risk-desk/commit/70c394101a2294cad0ac133ed90e42752b65918f))
* configure custom dark theme and server settings for Streamlit application ([63e5c07](https://github.com/maxin-dac/country-risk-desk/commit/63e5c077f85cf13ef439d9cd4302b86f2768769b))
* configure Streamlit dark theme and server settings ([bc9aaad](https://github.com/maxin-dac/country-risk-desk/commit/bc9aaad819e6aedc0140c237ae8d0b40b0ffa0fe))
* deterministic per-source reliability score ([e99019c](https://github.com/maxin-dac/country-risk-desk/commit/e99019c56f14fcb99c5bfe78f4a9ce6dd66cb475))
* enhance LLM integration with improved JSON parsing, deduplication, and validation logic ([2896ab7](https://github.com/maxin-dac/country-risk-desk/commit/2896ab7ff194b8052c054050a9cf13100f84db08))
* full coverage — 215 countries x 7 indicators ([921916f](https://github.com/maxin-dac/country-risk-desk/commit/921916f0b4684f7f9b93a9f38624b69f917e6396))
* implement comparison module with charts, pivot tables, and signal counts ([fc1c43f](https://github.com/maxin-dac/country-risk-desk/commit/fc1c43f99d16b54356253d19aa32cabb211c4176))
* implement comparison module, refactor dashboard logic, and introduce multi-language support components ([6eb6afc](https://github.com/maxin-dac/country-risk-desk/commit/6eb6afc33e2025ae961f7364f5599deb25f84621))
* implement core engine components, data fetching scripts, and macro indicator dataset for country risk analysis. ([4eff838](https://github.com/maxin-dac/country-risk-desk/commit/4eff83830fe2862aa050879ea2abcecf5edf6677))
* implement core engine for automated country risk reporting including data handling, web search, LLM orchestration, and internationalization. ([b83ec26](https://github.com/maxin-dac/country-risk-desk/commit/b83ec26cf1c90a8e9a3400fd640d92ced44588cf))
* implement core risk desk modules including data loading, analytics, projections, and PDF export functionality ([93adf86](https://github.com/maxin-dac/country-risk-desk/commit/93adf8670bf8f96c2ec0ba77bfe58c1fb84bd2eb))
* implement country risk monitoring framework with data ingestion scripts, i18n support, and analysis tools ([d3815ca](https://github.com/maxin-dac/country-risk-desk/commit/d3815ca71b9adcbd026e088a696f02ba78844a39))
* implement country risk scoring engine and dashboard visualization modules ([c9900fd](https://github.com/maxin-dac/country-risk-desk/commit/c9900fd7c0649e2ec970b0b2886cc6d2abfd3166))
* implement custom dark theme and modular source modules for alerts, ratings, and analytics ([a562ed5](https://github.com/maxin-dac/country-risk-desk/commit/a562ed5c20469dcba0b49838dc4c726d983e8a76))
* implement deterministic reporting engine with multi-source web search and static rating modules ([2af1b67](https://github.com/maxin-dac/country-risk-desk/commit/2af1b676f02b865564531023df14c55bd55beb72))
* implement i18n module for UI strings, country names, and indicator labels ([a10a24e](https://github.com/maxin-dac/country-risk-desk/commit/a10a24e84a123f83f4386658755ed2175f9263aa))
* implement internationalization and country comparison visualization modules ([0057dd2](https://github.com/maxin-dac/country-risk-desk/commit/0057dd2e6a0a0f72d1a3f9f8a2def1603e5aaeb7))
* implement internationalization module and update report generation logic ([94af4e1](https://github.com/maxin-dac/country-risk-desk/commit/94af4e1f6f3dd77f95d4372bd019dd4889674a7b))
* implement modular i18n support, custom UI theme, and update page configuration ([3d35bbe](https://github.com/maxin-dac/country-risk-desk/commit/3d35bbe264b0c81719e96c8e663e1d042e646750))
* implement modular ratings system, custom UI theme, and supporting datasets ([bd37aa0](https://github.com/maxin-dac/country-risk-desk/commit/bd37aa0a2f033bbd3d8a260c6394a8a46885335a))
* implement sovereign rating calculation proxy and official data lookup module ([2b1258f](https://github.com/maxin-dac/country-risk-desk/commit/2b1258f2bc1079ad16da0175095563422ed52561))
* implement web search utility using Tavily API for macroeconomic data retrieval and source ranking ([42ae837](https://github.com/maxin-dac/country-risk-desk/commit/42ae837da10da8744e1f3677962c67c24b508b15))
* initialize configuration module with environment variable support and default settings ([0bde96e](https://github.com/maxin-dac/country-risk-desk/commit/0bde96ee8516a14aef455065dcf74ca296939afb))
* initialize repository and implement backend modules for data fetching and processing ([73a7020](https://github.com/maxin-dac/country-risk-desk/commit/73a7020228477744e1fabf2a91742aeee5846362))
* integrate interactive sovereign rating dashboard with maps, distributions, and summary statistics ([da984ee](https://github.com/maxin-dac/country-risk-desk/commit/da984ee67c5118f8d38a69c596539c4d96c61948))
* integrate sovereign rating lookup with CSV data and display cards in UI ([3c30d50](https://github.com/maxin-dac/country-risk-desk/commit/3c30d505ed250f8a3f346742498a8b0558c983a5))
* introduce ui_render.py for modular report templating and relocate rating card display in app.py ([ddc9580](https://github.com/maxin-dac/country-risk-desk/commit/ddc9580c6983e9fa5a8718df9b40afcb4b29bf91))
* live search mode with server-side keys, visitors need nothing ([c849020](https://github.com/maxin-dac/country-risk-desk/commit/c849020a44c69d4011cd68a8eb0d0af803fbd579))
* lot 1 indicators (external, fiscal, reserves, social) + canonical bulk fetch ([e2856c1](https://github.com/maxin-dac/country-risk-desk/commit/e2856c1c91f037d225934dad57391518866086c3))
* production-ready LLM routing with LiteLLM and OpenRouter fallback ([1254e16](https://github.com/maxin-dac/country-risk-desk/commit/1254e16d52c8a441596b261fadcdacfb6df1cbb2))
* production-ready LLM routing with LiteLLM fallbacks ([d6bc842](https://github.com/maxin-dac/country-risk-desk/commit/d6bc84219d940bffc3885d1026e0138e189f53b0))
* risk framework v2 - IMF/WGI data, scoring, dashboard, UX ([d7b8d93](https://github.com/maxin-dac/country-risk-desk/commit/d7b8d93e59e5464b032afbee7c0e0afb81601a41))


### Bug Fixes

* ajout openpyxl et requests dans requirements.txt pour fetch scripts ([603c5ab](https://github.com/maxin-dac/country-risk-desk/commit/603c5abd706d6cee055044e2a5be76e7a132b291))
* alert buttons use on_click callback for state jump ([c17c274](https://github.com/maxin-dac/country-risk-desk/commit/c17c274a2b4a95d92a9f384a14b6acad648d2c9a))
* build_docs - ajouter le projet au sys.path ([5d53702](https://github.com/maxin-dac/country-risk-desk/commit/5d537029c3350e503c5e3a3cf32d478226790f8a))
* canonical fetch script (dynamic catalog, incremental) ([a04345b](https://github.com/maxin-dac/country-risk-desk/commit/a04345b6a15d7c087c92569654ca83372477ae1a))
* correction syntaxe render.yml + suppression variables LLM obsolètes ([8afd21c](https://github.com/maxin-dac/country-risk-desk/commit/8afd21c027ba25db5e7e6231aa40620153fe1d9b))
* corrections critiques pour déploiement Streamlit Cloud (ui_theme, ui_render, app) ([a36cde6](https://github.com/maxin-dac/country-risk-desk/commit/a36cde673f3cb9a836974cbdb91a9dfc9ca8a20c))
* dotenv loading, search constants, live mode ([618af63](https://github.com/maxin-dac/country-risk-desk/commit/618af638ccfea4850940b5302b378b204dd68d4e))
* fail loudly on empty World Bank country list ([e3aff44](https://github.com/maxin-dac/country-risk-desk/commit/e3aff44cb1b96e564e7e09d2a581c5e276e9cc5e))
* ISO3 in 'id' field; commit country catalog ([b011d5a](https://github.com/maxin-dac/country-risk-desk/commit/b011d5a244e37f8277be5ca8fcd773198f9232b3))
* réécriture complète des 3 fichiers critiques ([8032dff](https://github.com/maxin-dac/country-risk-desk/commit/8032dffc11546c8c5794c5dc8db7ef17389d8547))
* reecriture complete des 3 fichiers critiques pour Streamlit Cloud ([7486ca8](https://github.com/maxin-dac/country-risk-desk/commit/7486ca8c3642ba9b3bbbd0981a375f045581548f))
* reecriture complete ui_theme.py, ui_render.py, app.py pour Streamlit Cloud ([f2f54fb](https://github.com/maxin-dac/country-risk-desk/commit/f2f54fb8a26968289025a78cebb62bced615264e))
* reecriture de tous les fichiers critiques pour Streamlit Cloud ([609c8c0](https://github.com/maxin-dac/country-risk-desk/commit/609c8c01c73906d4c0b9083d34074dc1ddcd71c8))
* remove unused session synchronization service and associated utility files ([b33fe80](https://github.com/maxin-dac/country-risk-desk/commit/b33fe804cf8da4da16873e583a8ec4853b43823e))


### Performance Improvements

* bulk country requests — 24 API calls instead of 650 ([35b3dba](https://github.com/maxin-dac/country-risk-desk/commit/35b3dba05be03bde037525b2cf61ef4f31af84b8))


### Reverts

* remove reliability score (domain chips + validation carry the trust signal) ([2302af3](https://github.com/maxin-dac/country-risk-desk/commit/2302af31db71ed0633c725902553bf811b6c70d4))
