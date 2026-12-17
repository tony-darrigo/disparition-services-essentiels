# Disparition des services essentiels : un indice de fragilité des communes

Mesurer la fragilité des communes face à la disparition des services essentiels pour aider un département à cibler ses aides.

## 1. Le problème

- **Contexte** : Dans de nombreuses communes, les services essentiels disparaissent les uns après les autres : médecin, pharmacie, commerce alimentaire, poste. En Isère, 17 communes ont perdu leur médecin généraliste entre 2020 et 2025, et 16 communes ont perdu leur dernier service essentiel. Les collectivités ont des moyens limités et doivent choisir où intervenir.
- **Question centrale** : Comment repérer les communes les plus menacées par la disparition des services essentiels pour cibler les aides du département ?
- **Utilisateur** : Les élus et le service aménagement du territoire d'un conseil départemental, chaque année, au moment de répartir les aides (maisons de santé, commerces multiservices, France Services).

## 2. Les données

| Source | Type | Ce qu'elle apporte |
| --- | --- | --- |
| BPE en évolution 2015-2025, INSEE | Fichier CSV dans un zip : lien trouvé par scraping de la page INSEE, puis téléchargé par le code | Présence ou absence de chaque équipement, par commune |
| Grille communale de densité 2025, INSEE | Fichier Excel, téléchargé par le code | Type de chaque commune (urbaine, intermédiaire, rurale) |
| Populations des communes de l'Isère, geo.api.gouv.fr | API, interrogée par le code | Nombre d'habitants par commune |
| APL des médecins généralistes, DREES | Fichier Excel, téléchargé à la main (page dynamique, téléchargement interdit aux robots) | Accès aux médecins par commune, de 2022 à 2024 |
| Coordonnées des communes de l'Isère, geo.api.gouv.fr | API, interrogée par le code | Centre de chaque commune (latitude, longitude), pour la carte du tableau de bord |

La BPE nationale (2,26 millions de lignes) est aussi chargée dans **BigQuery**, un système big data, pour l'interroger en SQL à l'échelle de toute la France (`03b_bigquery`).

## 3. L'organisation du dépôt

- `data/raw/` : les données brutes, telles que reçues, jamais modifiées
- `data/processed/` : les données nettoyées, prêtes pour l'analyse
- `notebooks/` : les notebooks Jupyter d'exploration et d'analyse
- `scripts/` : les scripts Python du projet
- `sql/` : les requêtes SQL
- `api/` : l'API du projet
- `dashboard/` : la capture et la documentation du rapport Power BI (le fichier `.pbix` est fourni avec le rendu)
- `docs/` : la fiche projet et les documents du projet
- `soutenance/` : le support de soutenance (PowerPoint et PDF de secours)

## 4. L'avancement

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

- **175 communes sur 512** sont fragiles (1 sur 3), où vivent **94 245 habitants** (7,3 % de la population de l'Isère).
- La fragilité est **rurale** : 18,4 % des habitants des communes rurales vivent dans une commune fragile, contre 7,3 % en moyenne en Isère. Aucune commune urbaine dense n'est fragile, mais 12 communes urbaines intermédiaires le sont.
- Les services les plus touchés entre 2020 et 2025 sont la **boulangerie (8,8 %)**, le **médecin généraliste (8,3 %)** et le **commerce alimentaire (8,2 %)**.
- **16 communes** ont perdu leur dernier service essentiel.
- **À l'échelle nationale**, l'Isère perd moins de services que la moyenne (5,1 % entre 2020 et 2025, contre 6,6 % en France, 73e département sur 101). Ce chiffre départemental masque pourtant 175 communes fragiles : c'est pourquoi l'indice est calculé par commune.
- **Des résultats vérifiés** : le classement est confirmé par une source indépendante (les communes fragiles ont 2 fois plus souvent un faible accès aux médecins), et il change peu avec d'autres pondérations (174 à 184 communes fragiles au lieu de 175).

## 6. Ce qui a changé depuis la fiche projet

La fiche projet (`docs/fiche_projet.docx`) fixait le cadre de départ. Elle est gardée telle quelle. Voici ce que l'analyse des données a fait évoluer, et pourquoi.

| Prévu dans la fiche | Réalisé | Pourquoi | Détail |
| --- | --- | --- | --- |
| Pertes de services depuis **2015** | Période **2020-2025** | Le médecin et la pharmacie n'ont pas de données en 2015 dans la BPE | `02_collecte`, `services_essentiels.md` |
| Indice combinant 3 éléments, dont l'**accès aux médecins (APL)** | Indice à 2 éléments : services absents (60 %) et services perdus (40 %) | L'APL ne concerne qu'un service sur six, n'a pas de dynamique et ne se mesure pas sur la même échelle. Il sert de **validation externe** : les communes fragiles ont un accès aux médecins nettement plus faible | `indice_fragilite.md`, `05_indice` |
| Services à définir | **6 services** ; la banque est écartée | La définition INSEE de la banque inclut des points-contacts et des agences non déclarées : sa hausse (+453 communes) n'est pas fiable | `services_essentiels.md` |
| Taux de perte **par commune** | Gardé dans l'indice (c'est **B**), complété par un taux de perte **par service** | Le taux par service montre **quels** services disparaissent (boulangerie, médecin, commerce alimentaire) | `05_indice`, tableau de bord |
| Population au-dessus d'un **seuil** de fragilité | Seuil fixé à **60** | C'est le score d'une commune sans aucun service : « fragile » = aussi mal ou plus mal lotie. Un test de sensibilité montre que le résultat change peu avec d'autres pondérations (174 à 184 communes) | `indice_fragilite.md`, `05_indice` |
| Un seul niveau « fragile » | **Deux niveaux** : « en perte » et « sans service » | Les deux situations n'appellent pas le même type d'aide : agir vite ou trouver des solutions durables | `indice_fragilite.md` |
| 4 sources | **5 sources** | Les coordonnées des communes ont été ajoutées pour la carte du tableau de bord | `02_collecte` |
| Collecte par fichiers et API | **Scraping** ajouté pour la BPE | Le code lit la page INSEE pour trouver le lien du fichier, au lieu d'une adresse écrite en dur : la collecte résiste à un changement de nom du fichier. L'APL reste téléchargée à la main : la page de la DREES est dynamique et son `robots.txt` interdit le téléchargement aux robots | `02_collecte` |
| Stockage dans MySQL | MySQL, **et BigQuery** pour la BPE nationale | Le projet n'utilise que l'Isère, mais la BPE couvre toute la France : BigQuery permet de stocker le fichier national et d'en extraire par SQL ce dont on a besoin. Il situe l'Isère parmi les départements, et confirme les chiffres de MySQL | `03b_bigquery` |

## 7. Reproduire le projet

### Prérequis

- **Python 3.14** (projet réalisé avec Anaconda) et **JupyterLab**
- **MySQL Server** en local (port 3306), avec un compte administrateur (par exemple `root`)
- **Power BI Desktop**, seulement pour ouvrir ou reconstruire le tableau de bord
- **Un compte Google Cloud** avec BigQuery (le bac à sable gratuit suffit), seulement pour `03b_bigquery`. Il faut y créer un dataset `bpe_france` (emplacement : UE), et remplacer `PROJET` par l'identifiant de son propre projet.

### Installation

```
pip install -r requirements.txt
```

Le fichier `.env.exemple` liste les 4 variables nécessaires. Le vrai fichier `.env` est créé automatiquement par les notebooks (`03_requetes` pour le compte MySQL, `07_api` pour le compte `analyste` et la clé d'API). Il ne part jamais sur GitHub.

### Les données

Les données ne sont pas sur GitHub (trop lourdes) : `data/raw/` et `data/processed/` sont vides après un clonage.

- `02_collecte` télécharge automatiquement 4 des 5 sources. Un fichier déjà présent n'est jamais retéléchargé.
- **L'APL (DREES) doit être téléchargée à la main** : la page du portail est dynamique et son `robots.txt` interdit le téléchargement aux robots. Le lien et le détail sont dans `02_collecte`. Il faut ranger le fichier sous le nom `data/raw/apl_medecins_generalistes.xlsx`.
- Les résultats du projet ont été calculés sur les fichiers téléchargés les 2 et 7 décembre 2026. Une version plus récente publiée par l'INSEE ou la DREES peut donner des chiffres légèrement différents.

### Ordre d'exécution

Les notebooks se lancent depuis le dossier `notebooks/`, dans cet ordre, avec **Kernel > Restart Kernel and Run All Cells** :

| Étape | Notebook | Ce qu'il produit |
| --- | --- | --- |
| 1 | `02_collecte` | Les 5 sources dans `data/raw/` |
| 2 | `03_requetes` | La base de travail `services_38`, puis les fichiers des services par commune et de la présence des services dans `data/processed/` |
| 2 bis | `03b_bigquery` (facultatif) | La BPE nationale dans BigQuery, l'extraction de l'Isère comparée à MySQL et le classement des départements (`bigquery_*.csv` dans `data/raw/`) |
| 3 | `04_preparation` | Le dataset final des 512 communes (`dataset_communes_38.csv`), aussi recréé par `scripts/pipeline.py` |
| 4 | `05_indice` | L'indice, les niveaux et les vérifications (`indice_fragilite_communes.csv`) |
| 5 | `06_base` | La base finale `fragilite_isere`, aussi reconstruite par `scripts/charger_base.py` |
| 6 | `07_api` | Le compte `analyste`, la clé d'API, puis les tests de toutes les routes |
| 7 | Power BI | Le tableau de bord, alimenté par l'API (voir `dashboard/README.md`) |

`03b_bigquery` est facultatif : il demande un compte Google, et aucun autre notebook n'utilise ses résultats. La chaîne principale reste donc reproductible sans compte Google.

**Deux bases MySQL** : `services_38` est la base **de travail** de l'exploration SQL (`03_requetes`) : elle contient la BPE brute. `fragilite_isere` est la base **finale**, modélisée, que lisent l'API et le tableau de bord.

**Si les données sources changent**, il suffit de relancer, dans l'ordre : `02_collecte` → `03_requetes` → `scripts/pipeline.py` → `05_indice` → `scripts/charger_base.py`. L'API et le tableau de bord lisent ensuite automatiquement les nouvelles valeurs (dans Power BI, il faut cliquer sur **Actualiser**).

**Test de reproductibilité** : le 11/12/2026, le dépôt a été cloné dans un dossier vide et exécuté de bout en bout en suivant ce README, avec les mêmes fichiers sources et le même fichier `.env` (pour conserver le compte `analyste` existant). Les 7 notebooks et les 2 scripts tournent sans erreur, et les fichiers produits (les 5 de `data/processed/` et les 2 résultats BigQuery) sont identiques, octet par octet, à ceux du projet.

## 8. La documentation

| Document | Contenu |
| --- | --- |
| [Fiche projet](docs/fiche_projet.docx) | Le sujet, la question centrale, les sources et les KPI |
| [Services essentiels](docs/services_essentiels.md) | Les 6 services retenus, leurs codes BPE, les services écartés et les limites |
| [Indice de fragilité](docs/indice_fragilite.md) | La formule, les choix de pondération, les niveaux, les résultats et les vérifications |
| [02_collecte](notebooks/02_collecte.ipynb) | Collecte des 5 sources (fichiers, API, scraping), téléchargées une seule fois |
| [03_requetes](notebooks/03_requetes.ipynb) | Chargement dans MySQL et requêtes SQL sur les services |
| [03b_bigquery](notebooks/03b_bigquery.ipynb) | La BPE nationale dans BigQuery : chargement, requêtes SQL, contrôle avec MySQL et comparaison des départements |
| [04_preparation](notebooks/04_preparation.ipynb) | Nettoyage, homogénéisation, jointure et contrôles : dataset final des 512 communes |
| [05_indice](notebooks/05_indice.ipynb) | Taux de perte, indice de fragilité, niveaux et population concernée |
| [pipeline.py](scripts/pipeline.py) | Le pipeline qui recrée le dataset final en une commande |
| [Dictionnaire de données](docs/dictionnaire_donnees.md) | Les 4 tables de la base, leurs colonnes, le schéma et les décisions prises |
| [Fiche RGPD](docs/fiche_rgpd.md) | Pourquoi le projet ne traite aucune donnée personnelle, et les bonnes pratiques appliquées : accès, sécurité, conservation |
| [06_base](notebooks/06_base.ipynb) | Modélisation, création, alimentation et contrôle de la base MySQL |
| [creer_tables.sql](sql/creer_tables.sql) | La création de la base fragilite_isere et de ses 4 tables |
| [charger_base.py](scripts/charger_base.py) | Le script qui reconstruit et contrôle la base en une commande |
| [07_api](notebooks/07_api.ipynb) | Démarrage et tests de l'API |
| [API](api/README.md) | Le mode d'emploi de l'API : lancement, clé, routes et sécurité |
| [Tableau de bord](dashboard/README.md) | Le rapport Power BI : sources, mesures DAX, visuels, résultats et limites |
| [Support de soutenance](soutenance/support_soutenance.pdf) | Les 13 diapositives de la présentation, et la diapositive de secours de la démo |

---
Tony D'Arrigo · Formation Data Analyst & IA · DataSuits
