# API de l'indice de fragilité des communes de l'Isère

Elle met à disposition les communes de l'Isère, leurs services essentiels, leur indice de fragilité et les indicateurs du projet, pour le tableau de bord du Département (Power BI) et les notebooks d'analyse.

## Lancer l'API

Prérequis : MySQL démarré, et la base `fragilite_isere` remplie (`07_api` le vérifie, et la reconstruit si elle est vide).

Notebook `notebooks/07_api.ipynb`, cellule `demarrer()`. L'API répond sur http://127.0.0.1:8000, et sa documentation interactive est sur http://127.0.0.1:8000/docs.

## S'authentifier

Chaque demande apporte la clé d'API dans l'en-tête `X-API-Key`. Sans elle, l'API répond 401.

L'API lit deux variables dans le fichier `.env`, à la racine du projet. Elles sont créées automatiquement par `07_api` (partie 1) :

| Variable | Rôle |
| --- | --- |
| `API_CLE` | La clé que chaque demande doit apporter |
| `MYSQL_ANALYSTE_MOT_DE_PASSE` | Le mot de passe du compte MySQL `analyste`, en lecture seule, avec lequel l'API lit la base |

Le `.env` ne part jamais sur GitHub. Le fichier `.env.exemple` montre les noms des variables, sans leurs valeurs.

## Les routes

| Méthode | Route | Paramètres | Ce qu'elle renvoie |
| --- | --- | --- | --- |
| GET | `/` | aucun | un message d'accueil |
| GET | `/services` | aucun | les 6 services essentiels de l'indice |
| GET | `/communes/{code_commune}` | le code INSEE, dans le chemin | une commune : services, indice, niveau et coordonnées (404 si inconnue) |
| GET | `/communes` | `niveau`, `type_commune` (facultatifs) | les communes, de la plus fragile à la moins fragile |
| GET | `/kpi/population-fragile` | aucun | communes, population et part de la population par niveau |
| GET | `/kpi/taux-perte` | aucun | taux de perte de chaque service entre 2020 et 2025 |

## Sécurité

- L'API se connecte avec le compte MySQL `analyste`, en lecture seule (`GRANT SELECT`).
- Chaque demande doit apporter la clé d'API : sans elle, réponse 401.
- Les filtres n'acceptent que les valeurs prévues : sinon, réponse 422.
- Données personnelles : aucune. Toutes les données décrivent des communes (détail dans `docs/fiche_rgpd.md`).