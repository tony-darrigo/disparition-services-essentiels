"""Crée et remplit la base MySQL fragilite_isere à partir des données préparées.

À lancer depuis le dossier notebooks/ :  %run ../scripts/charger_base.py
Relancer ce script reconstruit la base de zéro.
"""
import os
import sys
import logging

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

PROCESSED = "../data/processed/"
SQL = "../sql/"
NOM_BASE = "fragilite_isere"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.FileHandler("../base.log", encoding="utf-8"), logging.StreamHandler(sys.stdout)],
    force=True,
)
journal = logging.getLogger("base")


def connecter(nom_base=None):
    """Crée la connexion à MySQL. Le mot de passe est lu dans le fichier .env, jamais écrit ici."""
    load_dotenv("../.env")
    url = URL.create("mysql+pymysql", username=os.getenv("MYSQL_UTILISATEUR"), password=os.getenv("MYSQL_MOT_DE_PASSE"),
                     host="localhost", port=3306, database=nom_base)
    return create_engine(url)


def executer_sql(moteur, chemin):
    """Exécute un fichier .sql, instruction par instruction."""
    with open(chemin, encoding="utf-8") as fichier:
        lignes = [ligne for ligne in fichier if not ligne.strip().startswith("--")]
    instructions = [i.strip() for i in "".join(lignes).split(";") if i.strip()]
    with moteur.begin() as connexion:
        for instruction in instructions:
            connexion.execute(text(instruction))
    return len(instructions)


def creer_tables():
    nombre = executer_sql(connecter(), SQL + "creer_tables.sql")
    journal.info(f"Base {NOM_BASE} créée : {nombre} instructions SQL exécutées")


def charger(base):
    """Les tables parentes d'abord, puis les tables enfants."""
    communes = pd.read_csv(PROCESSED + "indice_fragilite_communes.csv", dtype={"code_commune": str})
    presences = pd.read_csv(PROCESSED + "presence_services_2020_2025.csv", dtype={"GEO": str})

    # 1. Les tables parentes
    pd.DataFrame({"libelle": communes["type_commune"].unique()}).to_sql("types_commune", base, if_exists="append", index=False)
    pd.DataFrame({"nom_service": presences["service"].unique()}).to_sql("services", base, if_exists="append", index=False)

    # 2. Les tables enfants, avec les numéros créés par MySQL
    types_base = pd.read_sql("SELECT id_type, libelle FROM types_commune", base)
    services_base = pd.read_sql("SELECT id_service, nom_service FROM services", base)

    communes_table = communes.merge(types_base, left_on="type_commune", right_on="libelle")
    communes_table = communes_table[["code_commune", "nom", "population", "id_type", "apl_medecins",
                                     "latitude", "longitude", "nb_services_2020", "nb_services_2025",
                                     "nb_services_perdus", "indice_fragilite", "niveau"]]
    communes_table.to_sql("communes", base, if_exists="append", index=False)

    presences_table = presences.merge(services_base, left_on="service", right_on="nom_service")
    presences_table = presences_table.rename(columns={"GEO": "code_commune"})
    presences_table = presences_table[["code_commune", "id_service", "present_2020", "present_2025"]]
    presences_table.to_sql("presences", base, if_exists="append", index=False)

    journal.info(f"Import : {len(types_base)} types, {len(services_base)} services, "
                 f"{len(communes_table)} communes, {len(presences_table)} présences")
    return communes, presences


def compter(base, requete):
    return pd.read_sql(requete, base).iloc[0, 0]


def controler(base, communes, presences):
    """Contrôles après import. Le script s'arrête si l'un d'eux échoue."""
    controles = {
        "volume : 512 communes": compter(base, "SELECT COUNT(*) FROM communes") == len(communes),
        "volume : 1358 présences": compter(base, "SELECT COUNT(*) FROM presences") == len(presences),
        "intégrité : aucune présence sans commune": compter(base, """SELECT COUNT(*) FROM presences p
                                                                     LEFT JOIN communes c ON p.code_commune = c.code_commune
                                                                     WHERE c.code_commune IS NULL""") == 0,
        "intégrité : aucune commune sans type": compter(base, """SELECT COUNT(*) FROM communes c
                                                                 LEFT JOIN types_commune t ON c.id_type = t.id_type
                                                                 WHERE t.id_type IS NULL""") == 0,
        "cohérence : même population que le fichier": compter(base, "SELECT SUM(population) FROM communes") == communes["population"].sum(),
        "cohérence : 63 services perdus": compter(base, """SELECT COUNT(*) FROM presences
                                                           WHERE present_2020 = 1 AND present_2025 = 0""") == 63,
    }
    for nom, resultat in controles.items():
        if resultat:
            journal.info(f"Contrôle OK : {nom}")
        else:
            journal.error(f"Contrôle ÉCHOUÉ : {nom}")
            raise ValueError(f"Contrôle échoué : {nom}")


def lancer():
    journal.info("Début du chargement de la base")
    creer_tables()
    base = connecter(NOM_BASE)
    communes, presences = charger(base)
    controler(base, communes, presences)
    journal.info(f"Fin : la base {NOM_BASE} est prête")


lancer()