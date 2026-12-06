"""Pipeline du projet : prépare le dataset final des 512 communes de l'Isère et le range dans data/processed/.
"""
import logging
import sys

import pandas as pd

RAW = "../data/raw/"
PROCESSED = "../data/processed/"

# Le journal : chaque message s'affiche sous la cellule et s'ajoute au fichier pipeline.log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S",
    handlers=[logging.FileHandler("../pipeline.log", encoding="utf-8"), logging.StreamHandler(sys.stdout)],
    force=True,
)
journal = logging.getLogger("pipeline")


def charger():
    """Lit mes 3 sources : la table des services (résultat SQL), la grille de densité et l'APL."""
    services = pd.read_csv(PROCESSED + "services_communes_2020_2025.csv", dtype={"code": str})
    grille = pd.read_excel(RAW + "grille_densite_2025.xlsx", sheet_name="Maille communale", skiprows=4, dtype={"CODGEO": str})
    apl = pd.read_excel(RAW + "apl_medecins_generalistes.xlsx", sheet_name="APL 2024", skiprows=8)
    journal.info(f"Chargement : {len(services)} communes (services), {len(grille)} lignes (grille), {len(apl)} lignes (APL)")
    return services, grille, apl


def nettoyer(source, colonne_code):
    """Recette 7 : doublons, lignes sans code commune, communes de l'Isère uniquement."""
    avant = len(source)
    source = source.drop_duplicates()
    source = source.dropna(subset=[colonne_code])                     # ex. la ligne des unités de l'APL
    source = source[source[colonne_code].str.startswith("38")]        # ma règle : l'Isère uniquement
    journal.info(f"Nettoyage ({colonne_code}) : {avant} -> {len(source)} lignes")
    return source


def homogeneiser_grille(grille):
    """Recette 8 : nom de colonne commun et colonnes utiles pour la grille de densité."""
    grille = grille.rename(columns={"CODGEO": "code_commune", "LIBDENS": "type_commune"})
    grille = grille[["code_commune", "type_commune"]]
    return grille


def homogeneiser_apl(apl):
    """Recette 8 : espaces, nom de colonne commun, colonnes utiles et APL en nombre."""
    apl.columns = apl.columns.str.strip()
    apl = apl.rename(columns={"Code commune INSEE": "code_commune", "APL aux médecins généralistes": "apl_medecins"})
    apl = apl[["code_commune", "apl_medecins"]].copy()
    apl["apl_medecins"] = pd.to_numeric(apl["apl_medecins"])     # lu comme du texte à cause de la ligne des unités
    return apl


def homogeneiser_services(services):
    """Recette 8 : nom de colonne commun pour la table des services."""
    services = services.rename(columns={"code": "code_commune"})
    return services


def assembler(services, grille, apl):
    """Recette 9 : jointure des 3 sources sur le code commune (left : on garde les 512 communes)."""
    donnees = services.merge(grille, on="code_commune", how="left")
    donnees = donnees.merge(apl, on="code_commune", how="left")
    journal.info(f"Jointure : {len(services)} lignes avant, {len(donnees)} lignes après")
    return donnees


def controler(donnees):
    """Recette 9 : les 5 contrôles qualité. Le pipeline s'arrête si l'un d'eux échoue."""
    controles = {
        "volume : 512 communes": len(donnees) == 512,
        "unicité : une seule ligne par commune": donnees.duplicated(subset=["code_commune"]).sum() == 0,
        "aucune case vide": donnees.isna().sum().sum() == 0,
        "types : l'APL est un nombre": str(donnees["apl_medecins"].dtype) == "float64",
        "cohérence : entre 0 et 6 services": donnees["nb_services_2020"].between(0, 6).all()
                                             and donnees["nb_services_2025"].between(0, 6).all(),
    }
    for nom, resultat in controles.items():
        if resultat:
            journal.info(f"Contrôle OK : {nom}")
        else:
            journal.error(f"Contrôle ÉCHOUÉ : {nom}")
            raise ValueError(f"Contrôle échoué : {nom}. Rien n'a été enregistré.")


def enregistrer(donnees):
    """Écrit le dataset final et le résumé par type de commune dans data/processed/."""
    resume = donnees.groupby("type_commune", as_index=False).agg(
        nb_communes=("code_commune", "count"),
        population=("population", "sum"),
        services_moyens_2020=("nb_services_2020", "mean"),
        services_moyens_2025=("nb_services_2025", "mean"),
        apl_moyen=("apl_medecins", "mean"),
    ).round(2)
    donnees.to_csv(PROCESSED + "dataset_communes_38.csv", index=False)
    resume.to_csv(PROCESSED + "resume_par_type_commune.csv", index=False)
    journal.info(f"Enregistrement : {len(donnees)} communes et {len(resume)} types de commune")


def lancer():
    """Enchaîne toutes les étapes, dans l'ordre."""
    journal.info("Début du pipeline")
    services, grille, apl = charger()
    grille = homogeneiser_grille(nettoyer(grille, "CODGEO"))
    apl = homogeneiser_apl(nettoyer(apl, "Code commune INSEE"))
    services = homogeneiser_services(services)
    donnees = assembler(services, grille, apl)
    controler(donnees)
    enregistrer(donnees)
    journal.info("Fin du pipeline")


lancer()
