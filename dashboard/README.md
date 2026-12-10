# Tableau de bord Power BI : fragilité des communes de l'Isère

## Objectif

Ce rapport s'adresse aux élus et aux services du **conseil départemental de l'Isère**.
Il répond à la question du projet : **quelles communes sont les plus menacées par la disparition des services essentiels, pour y cibler les aides du département ?**

Il se lit de haut en bas : les filtres, les chiffres clés, la répartition géographique, les explications, puis la liste des communes à cibler.

## Aperçu

![Aperçu du tableau de bord](apercu_tableau_de_bord.png)

> Le fichier interactif `tableau_de_bord_fragilite.pbix` n'est **pas** sur GitHub : il est fourni avec le dossier de rendu (voir [Limites et sécurité](#limites-et-sécurité)).

## Sources de données

Le rapport est alimenté par **l'API du projet** (`api/`), et non directement par les fichiers CSV. Il utilise donc les mêmes données, contrôlées, que la base MySQL `fragilite_isere`.

| Requête Power Query | Route de l'API | Contenu |
|---|---|---|
| `communes` | `GET /communes` | 512 communes, 12 colonnes (indice, niveau, coordonnées…) |
| `taux-perte` | `GET /kpi/taux-perte` | 6 services avec leur taux de perte 2020-2025 |

**Connexion** : Obtenir les données > Web > Avancé, avec l'en-tête HTTP `X-API-Key`. L'API doit être démarrée (`notebooks/07_api.ipynb`, fonction `demarrer()`).

**Transformations Power Query** : conversion de la liste JSON en table, développement des enregistrements, puis typage des colonnes (`code_commune` en texte, coordonnées et indice en décimal, nombres de services en entier).

**Modèle** : `latitude` et `longitude` sont classées dans les catégories de données *Latitude* et *Longitude* pour la carte, et `code_commune` est en *Ne pas résumer*.

**Pourquoi la route `/kpi/population-fragile` n'est pas chargée** : elle renvoie un chiffre déjà calculé, qui resterait figé quel que soit le filtre. Les chiffres clés sont donc recalculés par des mesures DAX, qui réagissent aux segments. La route sert de **contrôle** : la mesure doit retrouver la même valeur (94 245). C'est ce contrôle qui a permis de repérer, puis de corriger, une erreur de mesure avec le segment « Niveau » (voir « Mesures DAX »).

## Mesures DAX

```dax
Nombre de communes = COUNTROWS(communes)

Communes fragiles =
COALESCE(
    CALCULATE(COUNTROWS(communes), KEEPFILTERS(communes[niveau] <> "Non fragile")),
    0
)

Population fragile =
COALESCE(
    CALCULATE(SUM(communes[population]), KEEPFILTERS(communes[niveau] <> "Non fragile")),
    0
)

Part population fragile =
COALESCE(
    DIVIDE([Population fragile], CALCULATE(SUM(communes[population]), REMOVEFILTERS(communes[niveau]))),
    0
)

Communes passées à zéro service =
COALESCE(
    CALCULATE(COUNTROWS(communes), communes[nb_services_2025] = 0, communes[nb_services_perdus] > 0),
    0
)

Communes au total =
CALCULATE(COUNTROWS(communes), REMOVEFILTERS(communes[niveau]))

Population totale =
CALCULATE(SUM(communes[population]), REMOVEFILTERS(communes[niveau]))
```

Trois fonctions évitent des erreurs d'affichage :
- **`KEEPFILTERS`** : dans `CALCULATE`, un filtre sur la colonne `niveau` **remplace** le filtre du segment « Niveau » au lieu de s'y ajouter. Sans `KEEPFILTERS`, le segment « Fragile – en perte » affichait toujours 175 communes, et une part de 383,7 %.
- **`REMOVEFILTERS(communes[niveau])`** : la part, et les repères « sur un total de… » des cartes KPI (`Communes au total`, `Population totale`), sont toujours calculés sur **tous** les niveaux. Sans lui, le segment « Fragile – en perte » afficherait « 28 sur un total de 28 ». Le filtre sur le type de commune, lui, reste appliqué : avec « Rural », on obtient « 163 sur un total de 397 ».
- **`COALESCE(…, 0)`** : affiche 0 au lieu d'une case vide quand aucune commune ne correspond (par exemple « Urbain dense »).

### Vérification avec les segments

| Filtre | Communes fragiles | Habitants | Part | Zéro service |
| --- | --- | --- | --- | --- |
| Aucun | 175 | 94 245 | 7,3 % | 16 |
| Fragile – en perte | 28 | 24 561 | 1,9 % | 16 |
| Fragile – sans service | 147 | 69 684 | 5,4 % | 0 |
| Rural | 163 | 81 842 | 18,4 % | 15 |
| Urbain intermédiaire | 12 | 12 403 | 2,4 % | 1 |
| Urbain dense | 0 | 0 | 0,0 % | 0 |

**Validation croisée** : ces valeurs sont identiques à celles de `05_indice` et de l'API (`/kpi/population-fragile`). Les totaux se recoupent (163 + 12 = 175 communes, 81 842 + 12 403 = 94 245 habitants). Les 16 communes passées à zéro service sont exactement celles dont l'indice vaut 100, ce qui confirme la formule de l'indice.

## Visuels et choix

| Visuel | Contenu | Choix |
|---|---|---|
| 2 segments | Niveau, Type de commune | Vignettes horizontales, compactes |
| 5 cartes KPI | Communes fragiles, habitants concernés, part de la population, communes passées à zéro service, boulangeries perdues | Titres courts, valeurs recalculées selon les filtres (sauf la carte boulangeries) ; un repère sous les communes et les habitants (« sur un total de 512 »), pour donner un point de comparaison |
| Carte Azure Maps | Les 175 communes fragiles, colorées par niveau | Points de même taille ; les communes non fragiles sont retirées de la carte pour ne pas masquer les fragiles (la comparaison reste visible dans le graphique par type et dans les cartes KPI). Une taille selon la population aurait mis en avant les grandes villes, qui ne sont pas fragiles |
| Barres horizontales | Taux de perte par service | Triées par ordre décroissant, avec étiquettes ; les 3 services du quotidien (plus de 8 % de pertes) en gris foncé, les autres en gris clair. Le rouge n'est pas utilisé ici, car il signifie déjà « fragile – en perte » dans le rapport |
| Barres empilées à 100 % | Niveau de fragilité par type de commune | 100 % plutôt que des valeurs brutes : les communes rurales sont bien plus nombreuses, on compare donc des **proportions** |
| Tableau | Les 175 communes fragiles | Trié par indice décroissant ; barres de données sur une **échelle fixe de 0 à 100**, pour qu'une commune à 60 ne paraisse pas « vide » ; une colonne « Accès médecins (APL) », hors indice, en lecture complémentaire (voir `docs/indice_fragilite.md`) |

**Couleurs** : un niveau garde la même couleur dans tout le rapport : rouge sombre `#9E1B12` = fragile en perte, orange clair `#EFA13A` = fragile sans service, gris clair `#C4C9CF` = non fragile.

## Ce que montre le rapport

- **175 communes sur 512** (1 sur 3) sont fragiles, où vivent **94 245 habitants** (7,3 % de la population de l'Isère).
- La fragilité est **rurale** : avec le filtre *Rural*, la part de la population en commune fragile passe à **18,4 %**, contre **2,4 %** dans les communes urbaines intermédiaires et **0 %** dans les communes urbaines denses.
- Deux zones ressortent sur la carte : le **nord-ouest** (Bas-Dauphiné, Bièvre) et le **sud** (Trièves, Matheysine).
- Les services les plus touchés sont la **boulangerie (8,8 %)**, le **médecin généraliste (8,3 %)** et le **commerce alimentaire (8,2 %)**.
- **16 communes** ont perdu leur dernier service entre 2020 et 2025, dont une commune urbaine intermédiaire (Champagnier, 1 557 habitants).

## Limites et sécurité

- **Graphique par service et carte « Boulangeries »** : la table `taux-perte` n'est reliée à aucune autre table. Ces deux visuels portent donc sur toute l'Isère et **ne réagissent pas aux segments**. Une note de bas de page l'indique dans le rapport.
- **Export PDF** : le visuel Azure Maps ne s'exporte pas en PDF (la carte apparaît vide). L'aperçu est donc fourni en capture PNG.
- **Clé d'API** : l'en-tête `X-API-Key` est enregistré en clair dans les requêtes Power Query du `.pbix`. Pour ne pas publier ce secret, les fichiers `*.pbix` sont exclus du dépôt par le `.gitignore`, et le rapport est fourni avec le dossier de rendu.
- **Données importées** : le `.pbix` contient une copie des données. On peut l'ouvrir et l'utiliser sans l'API. Seule l'actualisation demande que l'API soit démarrée, avec une clé valide.

## Reconstruire le rapport

1. Démarrer MySQL, puis l'API (`notebooks/07_api.ipynb`, jusqu'à `demarrer()`).
2. Dans Power BI Desktop : Obtenir les données > Web > Avancé, avec l'URL `http://127.0.0.1:8000/communes` et l'en-tête `X-API-Key` = valeur de `API_CLE` du `.env`.
3. Convertir en table, développer les colonnes et typer comme décrit plus haut.
4. Répéter avec `http://127.0.0.1:8000/kpi/taux-perte`.
5. Créer les mesures DAX ci-dessus, puis les visuels.