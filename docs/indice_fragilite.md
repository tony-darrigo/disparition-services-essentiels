# Indice de fragilité des communes de l'Isère

## Objectif

L'indice de fragilité aide le Département de l'Isère à **repérer les communes les plus menacées par la disparition des services essentiels**, pour mieux cibler ses aides. Il donne à chaque commune un score de 0 (aucune fragilité) à 100 (fragilité maximale).

## Données utilisées

- **BPE en évolution (INSEE)** : présence ou absence de chaque service, par commune, en 2020 et en 2025.
- **Populations des communes** (geo.api.gouv.fr) : nom et population actuelle des 512 communes de l'Isère.
- **6 services essentiels** : médecin généraliste, pharmacie, boulangerie, commerce alimentaire, service postal, station-service (détail dans `services_essentiels.md`).
- **Période : 2020-2025.** Le médecin et la pharmacie n'ont pas de données en 2015.
- **APL des médecins généralistes 2024 (DREES)** : n'entre pas dans le calcul de l'indice. Il sert seulement à le **valider** (voir « Pourquoi l'accès aux médecins (APL) n'est pas dans l'indice »).

## Formule

- **A = services absents en 2025 ÷ 6** : la **situation actuelle**. Plus il manque de services, plus A est élevé.
- **B = services perdus entre 2020 et 2025 ÷ services présents en 2020** : la **dynamique**. B mesure la part de ses services que la commune a perdue. B vaut 0 si la commune n'avait aucun service en 2020.
- **Indice = 100 × (0,6 × A + 0,4 × B)**

Un service gagné ne compense pas un service perdu : une pharmacie qui arrive ne remplace pas un médecin qui part. On compte donc les **pertes**, pas le solde.

## Pourquoi 60 % / 40 %

La situation actuelle pèse plus que la dynamique, pour **ne pas oublier les communes qui n'ont déjà plus aucun service**. Si les pertes pesaient plus, on mettrait surtout en avant les communes qui avaient des services, et les petites communes rurales sans service depuis longtemps passeraient au second plan.

**Test de sensibilité** : avec d'autres pondérations, le nombre de communes fragiles change peu (184 en 50/50, 175 en 60/40, 174 en 70/30). Le choix 60/40 ne fabrique pas le résultat, il le précise à la marge (détail dans `05_indice`).

## Pourquoi B est une proportion

Perdre 1 service n'a pas le même poids selon ce que la commune avait :
- 1 service perdu sur 2, c'est **la moitié** de ses services (B = 0,5) ;
- 1 service perdu sur 6, c'est **un sixième** (B ≈ 0,17).

Diviser par 6 aurait donné le même score aux deux communes.

Conséquence assumée : une commune qui perd **son dernier service** obtient 100. C'est l'alerte maximale, et c'est le moment où l'aide du Département peut encore avoir un effet.

## Pourquoi l'accès aux médecins (APL) n'est pas dans l'indice

La fiche projet prévoyait d'intégrer l'APL (DREES) à l'indice. Il a été écarté du calcul pour trois raisons :

- **Il ne concerne qu'un seul service sur six.** L'ajouter donnerait un double poids à la santé, déjà comptée avec le médecin et la pharmacie.
- **Il n'a pas de dynamique.** Il est utilisé pour une seule année (2024), alors que l'indice mesure aussi les pertes entre 2020 et 2025.
- **Il ne se mesure pas sur la même échelle.** C'est un nombre de consultations par habitant, alors que les autres éléments comptent la présence de services. Les combiner demanderait un choix de pondération supplémentaire, difficile à justifier.

L'APL sert donc de **validation externe** : les communes fragiles ont un APL moyen de 2,36, contre 3,11 pour les communes non fragiles, et 63 % d'entre elles sont **sous-dotées** en médecins généralistes (APL inférieur ou égal à 2,5 consultations par an et par habitant, seuil de l'INSEE et de la DREES), contre 32 % des communes non fragiles (détail dans `05_indice`). Il complète aussi la limite « présence, pas accessibilité » : contrairement à la BPE, il tient compte des médecins des communes voisines.
12 communes ont un APL de 0 : ce n'est pas une valeur manquante, mais l'absence de consultation de médecin généraliste accessible dans le périmètre retenu par la DREES. Ce sont toutes des communes de montagne isolées (Oisans, Valbonnais, Matheysine, Vercors).

Source du seuil : [Insee Analyses Auvergne-Rhône-Alpes n° 187](https://www.insee.fr/fr/statistiques/fichier/8307592/ar_ina_187.pdf).

## Niveaux de fragilité

| Niveau | Règle | Communes |
|---|---|---|
| **Fragile – en perte** | indice ≥ 60 **et** au moins un service perdu | 28 |
| **Fragile – sans service** | indice ≥ 60 **et** aucun service perdu (aucun service ni en 2020 ni en 2025) | 147 |
| **Non fragile** | indice < 60 | 337 |

**Pourquoi le seuil de 60 ?** C'est exactement le score d'une commune qui n'a **aucun service** et n'en a perdu aucun (0,6 × 1 + 0,4 × 0 = 0,6). Être « fragile » veut donc dire être **aussi mal ou plus mal loti qu'une commune sans aucun service**. Le seuil n'est pas choisi pour obtenir un nombre de communes : il découle de la formule.

Les deux groupes fragiles **ne sont pas hiérarchisés**. Ils n'appellent pas le même type d'aide :
- **en perte** : agir vite (aider une reprise, soutenir le dernier commerce, attirer un médecin) ;
- **sans service** : solutions durables (services itinérants, transport, France Services).

Le niveau se décide sur la situation réelle, et pas seulement sur le score : Beaucroissant a un indice de 60 mais garde 2 services. Elle est donc classée « en perte », et non « sans service ».

## Résultats clés

- **175 communes fragiles** sur 512, soit **1 commune sur 3**.
- **94 245 habitants** vivent dans une commune fragile, soit **7,3 %** de la population de l'Isère (1,9 % « en perte » et 5,4 % « sans service »).
- Les communes fragiles sont **très petites** : environ 540 habitants en moyenne.
- **16 communes ont perdu leur dernier service** entre 2020 et 2025 (indice de 100).
- **163 communes** n'ont aucun des 6 services en 2025 (172 en 2020).
- **63 services perdus** dans **58 communes** entre 2020 et 2025.
- Taux de perte par service : boulangerie 8,8 %, médecin 8,3 %, commerce alimentaire 8,2 %, station-service 1,9 %, pharmacie 0,6 %, service postal 0,4 %.

## Vérifications effectuées

- Table finale : **512 lignes**, une par commune.
- Communes sans aucun service : **172 en 2020** et **163 en 2025**, avec deux méthodes différentes.
- Communes ayant perdu leur médecin : **17**, avec trois méthodes différentes (jointure, `MAX(CASE WHEN)`, filtre pandas).
- Total des pertes : **63**, identique par service et par commune.
- Indice : minimum **0**, maximum **100**.
- Communes à 60 : **148** = 147 communes sans service + Beaucroissant.
- Populations : la somme des trois niveaux donne bien **1 298 990** habitants.
- Robustesse : 174 à 184 communes fragiles avec d'autres pondérations, 175 sans la station-service, et 7,3 % de la population avec la population 2022 (détail dans `05_indice`).

## Limites

- **Peu de valeurs possibles** : avec 6 services et au plus 2 pertes, beaucoup de communes ont exactement le même score. L'indice classe des groupes de communes plus qu'il ne départage chaque commune.
- **Un même score peut recouvrir des situations différentes** (exemple : 60). Le détail des services doit toujours accompagner l'indice.
- **Très petites communes** : une seule fermeture peut faire passer une commune de 50 à 100.
- **Le seuil découle de la pondération** : avec un seuil fixé à 50, sans changer la formule, 246 communes seraient fragiles. Ce seuil n'aurait plus de sens précis, puisqu'il ne correspondrait plus au score d'une commune sans service.
- **Population actuelle**, pas celle de 2020.
- **Présence, pas accessibilité** : une commune sans médecin peut en avoir un à 5 minutes, dans la commune voisine.
- **Service postal** : le remplacement d'un bureau de poste par une agence postale communale n'est pas vu comme une perte.
- **Une perte ne rend pas toujours une commune fragile** : 14 des 17 communes qui ont perdu leur médecin restent « non fragiles », car elles gardent 2 à 5 services. L'indice mesure une fragilité d'ensemble. Le taux de perte par service (`05_indice`, route `/kpi/taux-perte`) montre ces pertes, et la table `presences` de la base garde le détail service par service.
- **Présence, pas nombre** : la BPE en évolution indique seulement si un service est présent ou absent. Une commune qui passe de 3 médecins à 1 garde la valeur 1 : cette baisse n'est pas vue.