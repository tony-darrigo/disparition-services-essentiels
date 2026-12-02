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
- **Contexte** : Dans de nombreuses communes, les services essentiels disparaissent les uns après les autres : médecin, pharmacie, commerce alimentaire, poste, distributeur de billets. Par exemple, la France métropolitaine comptait 40 804 distributeurs de billets fin 2025, contre 42 578 un an plus tôt. Les collectivités ont des moyens limités et doivent choisir où intervenir.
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
- `dashboard/` : le rapport Power BI et ses captures d'écran
- `docs/` : la fiche projet et les documents du projet

## 4. L'avancement

<!-- Les étapes de ton projet. La première est faite. Tu cocheras les suivantes une fois le module terminé, quand tu appliqueras chaque méthode à ton projet : remplace alors [ ] par [x]. -->
- [x] Sujet choisi, dossiers créés, dépôt publié
- [ ] Collecte des données
- [ ] Requêtes SQL
- [ ] Nettoyage et dataset final
- [ ] Stockage en base
- [ ] API
- [ ] Analyse et tableau de bord

---
Tony D'arrigo · Formation Data Analyst & IA · DataSuits
