<!--
  MODÈLE DE README — Pipeline Data, séquence 1, chapitre 5
  Les blocs comme celui-ci sont des consignes : GitHub ne les affiche pas.
  Remplace chaque [crochet] par ton texte, puis supprime les crochets.
  Repères Markdown : une ligne qui commence par # est un titre ; une ligne qui commence par - est une puce.
-->

# Disparition des services essentiels : un indice de fragilité des communes

<!-- Une phrase qui dit ce que fait ton projet. Exemple : « Prévoir la production de 6 boulangeries selon la météo pour réduire les invendus. » -->
Mesurer la fragilité des communes face à la disparition des services essentiels pour aider un département à cibler ses aides.

## 1. Le problème

<!-- Reprends ta fiche projet : le contexte en 2 ou 3 phrases, la question centrale, l'utilisateur. -->
- **Contexte** : Dans de nombreuses communes, les services essentiels disparaissent les uns après les autres : médecin, pharmacie, commerce alimentaire, poste. En Isère, 17 communes ont perdu leur médecin généraliste entre 2020 et 2025, et 16 communes ont perdu leur dernier service essentiel. Les collectivités ont des moyens limités et doivent choisir où intervenir.
- **Question centrale** : Comment repérer les communes les plus menacées par la disparition des services essentiels pour cibler les aides du département ?
- **Utilisateur** : Les élus et le service aménagement du territoire d'un conseil départemental, chaque année, au moment de répartir les aides (maisons de santé, commerces multiservices, France Services).

## 2. Les données

<!-- Une ligne par source envisagée, comme dans ta fiche projet. -->
| Source | Type | Ce qu'elle apporte |
| --- | --- | --- |
| BPE en évolution 2015-2025, INSEE | Fichier CSV dans un zip, téléchargé par le code | Présence ou absence de chaque équipement, par commune |
| Grille communale de densité 2025, INSEE | Fichier Excel, téléchargé par le code | Type de chaque commune (urbaine, intermédiaire, rurale) |
| Populations des communes de l'Isère, geo.api.gouv.fr | API, interrogée par le code | Nombre d'habitants par commune |
| APL des médecins généralistes, DREES | Fichier Excel, téléchargé à la main | Accès aux médecins par commune, de 2022 à 2024 |

## 3. L'organisation du dépôt

<!-- Laisse cette liste telle quelle : elle décrit les dossiers créés au chapitre 3. -->
- `data/raw/` : les données brutes, telles que reçues, jamais modifiées
- `data/processed/` : les données nettoyées, prêtes pour l'analyse
- `notebooks/` : les notebooks Jupyter d'exploration et d'analyse
- `scripts/` : les scripts Python du projet
- `sql/` : les requêtes SQL
- `api/` : l'API du projet
- `dashboard/` : la capture et la documentation du rapport Power BI (le fichier `.pbix` est fourni avec le rendu)
- `docs/` : la fiche projet et les documents du projet

## 4. L'avancement

<!-- Les étapes de ton projet. La première est faite. Tu cocheras les suivantes une fois le module terminé, quand tu appliqueras chaque méthode à ton projet : remplace alors [ ] par [x]. -->
- [x] Sujet choisi, dossiers créés, dépôt publié
- [x] Collecte des données
- [x] Requêtes SQL
- [x] Nettoyage et dataset final
- [x] Stockage en base
- [x] API
- [x] Analyse et tableau de bord
  - [x] Calcul de l'indice de fragilité et des niveaux
  - [x] Tableau de bord Power BI alimenté par l'API

## 5. Les résultats

![Tableau de bord](dashboard/apercu_tableau_de_bord.png)

- **175 communes sur 512** sont fragiles (1 sur 3), où vivent **94 245 habitants** (7,3% de la population de l'Isère).
- La fragilité est **rurale** : 18,4% de la population des communes rurales vit dans une commune fragile, contre aucune commune urbaine dense.
- Les services les plus touchés entre 2020 et 2025 sont la **boulangerie (8,8%)**, le **médecin généraliste (8,3%)** et le **commerce alimentaire (8,2%)**.
- **16 communes** ont perdu leur dernier service essentiel.

## 6. La documentation

| Document | Contenu |
| --- | --- |
| [Fiche projet](docs/fiche_projet.docx) | Le sujet, la question centrale, les sources et le planning |
| [Services essentiels](docs/services_essentiels.md) | Les 6 services retenus, leurs codes BPE, les services écartés et les limites |
| [Indice de fragilité](docs/indice_fragilite.md) | La formule, les choix de pondération, les niveaux, les résultats et les vérifications |
| [02_collecte](notebooks/02_collecte.ipynb) | Collecte des 4 sources (fichiers, API) |
| [03_requetes](notebooks/03_requetes.ipynb) | Chargement dans MySQL et requêtes SQL sur les services |
| [04_preparation](notebooks/04_preparation.ipynb) | Nettoyage, homogénéisation, jointure et contrôles : dataset final des 512 communes |
| [05_indice](notebooks/05_indice.ipynb) | Taux de perte, indice de fragilité, niveaux et population concernée |
| [pipeline.py](scripts/pipeline.py) | Le pipeline qui recrée le dataset final en une commande |
| [Dictionnaire de données](docs/dictionnaire_donnees.md) | Les 4 tables de la base, leurs colonnes, le schéma et les décisions prises |
| [06_base](notebooks/06_base.ipynb) | Modélisation, création, alimentation et contrôle de la base MySQL |
| [creer_tables.sql](sql/creer_tables.sql) | La création de la base fragilite_isere et de ses 4 tables |
| [charger_base.py](scripts/charger_base.py) | Le script qui reconstruit et contrôle la base en une commande |
| [07_api](notebooks/07_api.ipynb) | Démarrage et tests de l'API |
| [API](api/README.md) | Le mode d'emploi de l'API : lancement, clé, routes et sécurité |
| [Tableau de bord](dashboard/README.md) | Le rapport Power BI : sources, mesures DAX, visuels, résultats et limites |

---
Tony D'arrigo · Formation Data Analyst & IA · DataSuits
