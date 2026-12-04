# Indice de fragilité des communes de l'Isère

## Objectif

L'indice de fragilité aide le Département de l'Isère à **repérer les communes les plus menacées par la disparition des services essentiels**, pour mieux cibler ses aides. Il donne à chaque commune un score de 0 (aucune fragilité) à 100 (fragilité maximale).

## Données utilisées

- **BPE en évolution (INSEE)** : présence ou absence de chaque service, par commune, en 2020 et en 2025.
- **Populations des communes** (geo.api.gouv.fr) : nom et population actuelle des 512 communes de l'Isère.
- **6 services essentiels** : médecin généraliste, pharmacie, boulangerie, commerce alimentaire, service postal, station-service (détail dans `services_essentiels.md`).
- **Période : 2020-2025.** Le médecin et la pharmacie n'ont pas de données en 2015.

## Formule

- **A = services absents en 2025 ÷ 6** : la **situation actuelle**. Plus il manque de services, plus A est élevé.
- **B = services perdus entre 2020 et 2025 ÷ services présents en 2020** : la **dynamique**. B mesure la part de ses services que la commune a perdue. B vaut 0 si la commune n'avait aucun service en 2020.
- **Indice = 100 × (0,6 × A + 0,4 × B)**

Un service gagné ne compense pas un service perdu : une pharmacie qui arrive ne remplace pas un médecin qui part. On compte donc les **pertes**, pas le solde.

## Pourquoi 60% / 40%

La situation actuelle pèse plus que la dynamique, pour **ne pas oublier les communes qui n'ont déjà plus aucun service**. Si les pertes pesaient plus, on mettrait surtout en avant les communes qui avaient des services, et les petites communes rurales sans service depuis longtemps passeraient au second plan.

## Pourquoi B est une proportion

Perdre 1 service n'a pas le même poids selon ce que la commune avait :
- 1 service perdu sur 2, c'est **la moitié** de ses services (B = 0,5) ;
- 1 service perdu sur 6, c'est **un sixième** (B ≈ 0,17).

Diviser par 6 aurait donné le même score aux deux communes.

Conséquence assumée : une commune qui perd **son dernier service** obtient 100. C'est l'alerte maximale, et c'est le moment où l'aide du Département peut encore avoir un effet.

## Niveaux de fragilité

| Niveau | Règle | Communes |
|---|---|---|
| **Fragile – en perte** | indice ≥ 60 **et** au moins un service perdu | 28 |
| **Fragile – sans service** | indice ≥ 60 **et** aucun service perdu (aucun service ni en 2020 ni en 2025) | 147 |
| **Non fragile** | indice < 60 | 337 |

Les deux groupes fragiles **ne sont pas hiérarchisés**. Ils n'appellent pas le même type d'aide :
- **en perte** : agir vite (aider une reprise, soutenir le dernier commerce, attirer un médecin) ;
- **sans service** : solutions durables (services itinérants, transport, France Services).

Le seuil se base sur la situation réelle, et pas seulement sur le score : Beaucroissant a un indice de 60 mais garde 2 services. Elle est donc classée « en perte », et non « sans service ».

## Résultats clés

- **175 communes fragiles** sur 512, soit **1 commune sur 3**.
- **94 245 habitants** vivent dans une commune fragile, soit **7,3 %** de la population de l'Isère (1,9 % « en perte » et 5,4 % « sans service »).
- Les communes fragiles sont **très petites** : environ 540 habitants en moyenne.
- **16 communes ont perdu leur dernier service** entre 2020 et 2025 (indice de 100).
- **163 communes** n'ont aucun des 6 services en 2025 (172 en 2020).
- **63 services perdus** dans **58 communes** entre 2020 et 2025.
- Taux de perte par service : boulangerie 8,8%, médecin 8,3%, commerce alimentaire 8,2%, station-service 1,9%, pharmacie 0,6%, service postal 0,4%.

## Vérifications effectuées

- Table finale : **512 lignes**, une par commune.
- Communes sans aucun service : **172 en 2020** et **163 en 2025**, avec deux méthodes différentes.
- Communes ayant perdu leur médecin : **17**, avec trois méthodes différentes (jointure, `MAX(CASE WHEN)`, filtre pandas).
- Total des pertes : **63**, identique par service et par commune.
- Indice : minimum **0**, maximum **100**.
- Communes à 60 : **148** = 147 communes sans service + Beaucroissant.
- Populations : la somme des trois niveaux donne bien **1 298 990** habitants.

## Limites

- **Peu de valeurs possibles** : avec 6 services et au plus 2 pertes, beaucoup de communes ont exactement le même score. L'indice classe des groupes de communes plus qu'il ne départage chaque commune.
- **Un même score peut recouvrir des situations différentes** (exemple : 60). Le détail des services doit toujours accompagner l'indice.
- **Très petites communes** : une seule fermeture peut faire passer une commune de 60 à 100.
- **Le seuil de 60 est un choix**, pas une vérité : un autre seuil changerait le nombre de communes fragiles (246 au seuil de 50).
- **Population actuelle**, pas celle de 2020.
- **Présence, pas accessibilité** : une commune sans médecin peut en avoir un à 5 minutes, dans la commune voisine.
- **Service postal** : le remplacement d'un bureau de poste par une agence postale communale n'est pas vu comme une perte.