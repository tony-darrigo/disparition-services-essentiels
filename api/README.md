# API de l'indice de fragilité des communes de l'Isère

Elle met à disposition les communes de l'Isère, leurs services essentiels, leur indice de fragilité et les indicateurs du projet, pour le tableau de bord du Département (Power BI) et les notebooks d'analyse.

## Lancer l'API

Notebook `notebooks/07_api.ipynb`, cellule `demarrer()`. L'API répond sur http://127.0.0.1:8000, et sa documentation interactive est sur http://127.0.0.1:8000/docs.

La base `fragilite_isere` doit être remplie : sinon, lancer `%run ../scripts/charger_base.py`.

## S'authentifier

Chaque demande apporte la clé d'API dans l'en-tête `X-API-Key`. La clé est rangée dans le fichier `.env`, qui ne part jamais sur GitHub.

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
- Données personnelles : aucune. Toutes les données décrivent des communes.