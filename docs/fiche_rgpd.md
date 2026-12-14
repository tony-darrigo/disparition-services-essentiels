# Fiche RGPD · l'indice de fragilité des communes de l'Isère

Le projet ne traite **aucune donnée personnelle**. Cette fiche, établie avec le modèle de fiche RGPD de la formation, le montre question par question, et liste les bonnes pratiques appliquées quand même.

Une **donnée personnelle** est une information sur une personne physique identifiée ou identifiable, directement (un nom) ou en recoupant plusieurs informations (CNIL). Une adresse IP en est une.

| Question | Réponse |
| --- | --- |
| **Le traitement** | Calcul d'un indice de fragilité pour les 512 communes de l'Isère, à partir de données publiques. Stockage dans MySQL (`services_38`, `fragilite_isere`) et dans BigQuery (`bpe_france`), puis mise à disposition par une API et un tableau de bord Power BI. |
| **La finalité** | Repérer les communes les plus menacées par la disparition des services essentiels, pour aider le Département à cibler ses aides. |
| **La base légale** | Aucune donnée personnelle : le RGPD ne demande pas de base légale. Les données sont des **informations publiques**, réutilisées selon leur licence : Licence Ouverte 2.0 (Etalab) pour l'INSEE et la DREES, licences open data pour geo.api.gouv.fr. Cette licence demande de citer la source et la date de mise à jour, et de ne pas altérer le sens des données : chaque source est citée dans `02_collecte`, avec sa date de téléchargement. |
| **Les personnes concernées** | Aucune. L'unité d'observation est la **commune**, jamais une personne. |
| **Les données d'origine** | BPE en évolution (INSEE) : présence ou absence de chaque type d'équipement, par commune et par année, sans nom ni adresse. Grille de densité (INSEE) : type et population de chaque commune. APL (DREES) : accès aux médecins et population, par commune. geo.api.gouv.fr : nom, code, population et centre géographique de chaque commune. |
| **Les données gardées (minimisation)** | Seulement les colonnes utiles à l'indice, décrites dans `dictionnaire_donnees.md`. Les requêtes SQL (MySQL et BigQuery) ne lisent que les colonnes nécessaires, sans `SELECT *`. |
| **Les données retirées, et pourquoi** | Le **fichier détaillé** de la BPE, qui donne la localisation précise de chaque équipement, n'est pas utilisé : savoir si un service est présent dans la commune suffit. Les colonnes techniques et les services non retenus restent dans les fichiers bruts de `data/raw/`, hors de la base finale. |
| **La pseudonymisation** | Sans objet : aucun identifiant de personne. Le code commune identifie un territoire, pas une personne. |
| **L'anonymisation** | Les données sont déjà agrégées par l'INSEE et la DREES au niveau de la commune. Seule nuance : dans une petite commune, « un médecin est présent » peut désigner un professionnel connu de tous. Mais l'information dit seulement qu'il y a au moins un médecin, elle est déjà publique (publiée par l'INSEE), et le projet n'ajoute rien sur la personne. |
| **Qui y accède** | MySQL : le compte administrateur pour construire les bases, et le compte `analyste` en lecture seule (`GRANT SELECT`), seul utilisé par l'API. API : une clé obligatoire (`X-API-Key`), sinon réponse 401. BigQuery : seulement le compte Google du projet, rien n'est partagé. |
| **La durée de conservation** | Pas de durée maximale imposée, puisque rien n'est personnel. Les fichiers sources sont gardés avec leur date de téléchargement, pour que les résultats restent reproductibles. La BPE est mise à jour chaque année : on la remplace alors par la nouvelle version. Dans BigQuery (bac à sable), la table est supprimée après 60 jours, puis rechargée par `03b_bigquery`. |
| **La sécurité** | Mots de passe et clé d'API dans le `.env`. Sont listés dans le `.gitignore`, donc jamais publiés sur GitHub : le `.env`, les données (`data/raw/`, `data/processed/`), les journaux (`*.log`) et le rapport Power BI (`*.pbix`, qui contient la clé d'API). Les comptes MySQL n'acceptent que les connexions venant de l'ordinateur lui-même (`'analyste'@'localhost'`), et l'API ne répond qu'en local (127.0.0.1). Le dataset BigQuery est stocké dans l'Union européenne. |
| **Les droits des personnes** | Sans objet : aucune personne n'est concernée. Une erreur dans une donnée source se signale à son producteur (INSEE, DREES). |

## Les points à surveiller

- **Les journaux de l'API** (`api.log`) enregistrent l'adresse IP de chaque appel. Ici, c'est toujours `127.0.0.1`, l'ordinateur lui-même, et non une personne. Si l'API était mise en ligne, ces adresses IP deviendraient des données personnelles : il faudrait les conserver entre 6 mois et 1 an au plus, comme le recommande la CNIL, puis les supprimer.
- **Si le Département ajoute des données personnelles** (les demandes d'aide, les coordonnées des maires…), il faudra remplir une nouvelle fiche **avant** de les ranger dans la base : base légale (mission d'intérêt public), minimisation, accès, durée de conservation, et avis du délégué à la protection des données du Département.

Pour vérifier une règle : www.cnil.fr.