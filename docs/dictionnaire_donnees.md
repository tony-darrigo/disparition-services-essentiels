# Dictionnaire de données · base `fragilite_isere`

Une ligne par colonne : son nom, son type, ses règles, ce qu'elle veut dire, et d'où elle vient.
La base est créée par `sql/creer_tables.sql` et remplie par `notebooks/06_base.ipynb` (étape par étape), ou par `scripts/charger_base.py` (en une seule commande, avec les contrôles).

## Schéma de la base (modèle physique, MPD)

![Schéma de la base fragilite_isere](schema_base.png)

## Table `types_commune` : une ligne par type de commune (3 lignes)

| Colonne | Type | Règles | Signification | Source |
| --- | --- | --- | --- | --- |
| id_type | INT | clé primaire, attribuée par MySQL | Numéro du type de commune | MySQL (AUTO_INCREMENT) |
| libelle | VARCHAR(30) | obligatoire, unique | Rural, Urbain intermédiaire ou Urbain dense | Grille communale de densité 2025, INSEE |

## Table `services` : une ligne par service essentiel (6 lignes)

| Colonne | Type | Règles | Signification | Source |
| --- | --- | --- | --- | --- |
| id_service | INT | clé primaire, attribuée par MySQL | Numéro du service | MySQL (AUTO_INCREMENT) |
| nom_service | VARCHAR(50) | obligatoire, unique | Médecin généraliste, Pharmacie, Boulangerie, Commerce alimentaire, Service postal, Station-service | Choix du projet (voir `services_essentiels.md`) |

## Table `communes` : une ligne par commune de l'Isère (512 lignes)

| Colonne | Type | Règles | Signification | Source |
| --- | --- | --- | --- | --- |
| code_commune | CHAR(5) | clé primaire | Code INSEE de la commune (ex. 38001) | geo.api.gouv.fr |
| nom | VARCHAR(100) | obligatoire | Nom de la commune | geo.api.gouv.fr |
| population | INT | obligatoire, ≥ 0 | Population actuelle de la commune | geo.api.gouv.fr |
| id_type | INT | obligatoire, clé étrangère → `types_commune` | Type de la commune | Grille communale de densité 2025, INSEE |
| apl_medecins | DECIMAL(5,3) | obligatoire, ≥ 0 | Accessibilité potentielle localisée aux médecins généralistes (consultations accessibles par habitant et par an) | APL 2024, DREES |
| latitude | DECIMAL(8,6) | obligatoire, entre 44,5 et 46 | Latitude du centre de la commune | geo.api.gouv.fr |
| longitude | DECIMAL(8,6) | obligatoire, entre 4,5 et 6,5 | Longitude du centre de la commune | geo.api.gouv.fr |
| nb_services_2020 | INT | obligatoire, entre 0 et 6 | Nombre des 6 services présents en 2020 | Calculé à partir de la BPE (`03_requetes`) |
| nb_services_2025 | INT | obligatoire, entre 0 et 6 | Nombre des 6 services présents en 2025 | Calculé à partir de la BPE (`03_requetes`) |
| nb_services_perdus | INT | obligatoire, entre 0 et 6 | Services présents en 2020 et absents en 2025 | Calculé (`05_indice`) |
| indice_fragilite | DECIMAL(4,1) | obligatoire, entre 0 et 100 | Indice de fragilité (voir `indice_fragilite.md`) | Calculé (`05_indice`) |
| niveau | VARCHAR(30) | obligatoire | Non fragile, Fragile – sans service ou Fragile – en perte | Calculé (`05_indice`) |

## Table `presences` : une ligne par commune et par service (1 358 lignes)

| Colonne | Type | Règles | Signification | Source |
| --- | --- | --- | --- | --- |
| id_presence | INT | clé primaire, attribuée par MySQL | Numéro de la ligne | MySQL (AUTO_INCREMENT) |
| code_commune | CHAR(5) | obligatoire, clé étrangère → `communes` | La commune | BPE en évolution, INSEE |
| id_service | INT | obligatoire, clé étrangère → `services` | Le service | BPE en évolution, INSEE |
| present_2020 | TINYINT | obligatoire, 0 ou 1 | 1 si le service est présent dans la commune en 2020 | BPE en évolution, INSEE |
| present_2025 | TINYINT | obligatoire, 0 ou 1 | 1 si le service est présent dans la commune en 2025 | BPE en évolution, INSEE |

Règles de la table : une seule ligne par commune et par service (`UNIQUE (code_commune, id_service)`).
Une commune qui n'a jamais eu un service n'a pas de ligne pour ce service : elle ne peut pas l'avoir perdu.
27 lignes valent 0 en 2020 et en 2025 : le service était présent en 2015, puis a disparu avant la période étudiée. Elles ne comptent ni comme présence, ni comme perte.

## Les décisions prises

- **Pourquoi 4 tables, et pas une seule ?** Chaque information est rangée une seule fois. Le type de commune et le nom des services sont stockés dans leur propre table, et les autres tables y font référence par un numéro. Une faute de frappe sur un libellé est donc impossible.
- **Quelles colonnes ne sont pas stockées, et pourquoi ?** `score_absence` et `score_perte` sont des étapes intermédiaires du calcul de l'indice. Le libellé du type de commune est remplacé par son numéro. Le détail des codes BPE de chaque service est documenté dans `services_essentiels.md`.
- **Pourquoi ces clés primaires ?** Le code INSEE identifie déjà chaque commune de façon unique et stable : c'est une clé naturelle. Pour les types, les services et les présences, MySQL attribue un numéro.
- **Pourquoi stocker des résultats calculés ?** Le nombre de services, l'indice et le niveau peuvent être recalculés à partir des présences. Ils sont stockés pour que l'API et le tableau de bord les lisent directement, sans refaire le calcul. Ce sont des résultats d'analyse produits par `05_indice`, jamais saisis à la main.
- **Le niveau** a seulement 3 valeurs possibles. Il pourrait avoir sa propre table, comme le type de commune. Il est gardé en texte, parce que c'est un résultat recalculé à chaque lancement de `05_indice`, et non une donnée source.
- **Données personnelles : non.** Toutes les données décrivent des communes, et viennent de sources publiques en open data (INSEE, DREES, geo.api.gouv.fr). La fiche RGPD le montre question par question, avec les bonnes pratiques appliquées quand même : `fiche_rgpd.md`.
- **Pourquoi une deuxième base, `services_38` ?** C'est la base **de travail** de la séquence 3 (`03_requetes`) : elle contient la BPE brute de l'Isère et a servi aux requêtes d'exploration. Elle n'est pas modélisée. Seule `fragilite_isere` est la base finale, lue par l'API et le tableau de bord.