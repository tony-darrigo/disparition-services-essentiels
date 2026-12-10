# Services essentiels retenus pour l'indice de fragilité

## Objectif

Ce document liste les services utilisés pour calculer l'indice de fragilité des communes de l'Isère. Il explique pourquoi chaque service a été retenu ou écarté, et comment il est compté.

## Source et période

- **Source** : Base permanente des équipements (BPE) en évolution, INSEE.
- **Ce que contient la base** : pour chaque commune et chaque année, si un type de service est présent (1) ou absent (0).
- **Période retenue : 2020-2025.** Le médecin, la pharmacie et la banque n'ont pas de données en 2015. Pour comparer tous les services sur la même période, l'indice commence en 2020.

## Les 6 services retenus

| Service | Code(s) BPE | Pourquoi il est essentiel |
|---|---|---|
| Médecin généraliste | D265 | Premier accès aux soins, sans lui il faut se déplacer pour se soigner |
| Pharmacie | D307 | Accès aux médicaments, souvent lié à la présence d'un médecin |
| Boulangerie | B207 | Commerce du quotidien et lieu de lien social dans les villages |
| Commerce alimentaire | B201, B202, B105 | Faire ses courses sans prendre la voiture |
| Service postal | A206, A207, A208 | Courrier, colis et services bancaires de base |
| Station-service | B316 | Indispensable dans les territoires où tout se fait en voiture |

## Règles de calcul

- Une commune **a le service** si au moins un des codes est présent (valeur 1) l'année concernée.
- **Commerce alimentaire** : supérette (B201), épicerie (B202) ou supermarché (B105). Un seul des trois suffit.
- **Service postal** : bureau de poste (A206), relais poste (A207) ou agence postale (A208). Un seul des trois suffit.
- Une commune **absente du fichier** pour un service n'a jamais eu ce service : elle est comptée comme « absent ».
- Une commune **perd un service** si elle l'avait en 2020 et ne l'a plus en 2025.
- On compte les **services perdus**, pas le solde : un service gagné ne compense pas un service perdu (une pharmacie qui arrive ne remplace pas un médecin qui part).
- Le **taux de perte** d'un service = communes qui l'ont perdu entre 2020 et 2025 ÷ communes qui l'avaient en 2020.

## Services écartés et limites

- **Banque (A203)** : sa définition officielle (fichier `TYPEQU_evol_25.csv` de l'INSEE, dans `data/raw/`) précise que la catégorie contient des points-contacts administratifs impossibles à distinguer des guichets, et que la déclaration des agences bancaires n'est pas obligatoire. Son évolution (+453 communes en France entre 2020 et 2025) n'est donc pas fiable pour mesurer des fermetures. Elle est retirée de l'indice. Le service postal couvre en partie les besoins bancaires de base.
- **Infirmier** : aucun code infirmier n'existe dans la BPE en évolution.
- **École et distributeur de billets** : non disponibles dans la BPE en évolution.
- **Hypermarché (B104)** : écarté, car il attire des clients de plusieurs communes et ne reflète pas un service de proximité.
- **Autres commerces alimentaires (B210)** : écartés, car la catégorie est trop large et ne garantit pas de pouvoir faire ses courses.
- **Centres et maisons de santé (D108, D113)** : pas comptés dans l'indice, mais gardés pour l'analyse. Ils peuvent expliquer pourquoi une commune garde un accès aux soins.
- **Service postal** : un bureau de poste remplacé par une agence postale communale ou un relais poste compte toujours comme « service postal présent ». L'indice ne voit donc pas cette baisse de qualité du service (horaires réduits, moins d'opérations possibles).
- **Présence, pas accessibilité** : la BPE indique si un service est présent **dans** la commune, pas s'il est accessible à proximité. Une commune sans médecin peut en avoir un à 5 minutes, dans la commune voisine.
- **Station-service (B316)** : l'INSEE la diffuse « avec réserve » : seules les stations vendant plus de 500 000 litres de carburant par an sont obligées de se déclarer (précautions d'utilisation de la BPE en évolution, dans `data/raw/`). Les petites stations rurales peuvent donc manquer, et une perte peut n'être qu'un effet de seuil. Elle est **gardée** dans l'indice, car le test le montre : sans elle, l'indice donne toujours 175 communes fragiles (1 commune entre, 1 sort, 7,2 % de la population au lieu de 7,3 %). En Isère, 13 communes ont gagné une station-service et 2 en ont perdu une, ce qui est cohérent avec cet effet de seuil (détail dans `05_indice`).