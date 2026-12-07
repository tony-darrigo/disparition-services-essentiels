"""L'API de l'indice de fragilité : les communes de l'Isère, leurs services essentiels et les indicateurs du projet."""
import os
import secrets
from typing import Literal

from fastapi import Depends, FastAPI, HTTPException, Query, Security
from fastapi.security import APIKeyHeader

from base import lire

cle_api = APIKeyHeader(name="X-API-Key", auto_error=False)


def verifier_cle(cle: str | None = Security(cle_api)):
    """Refuse toute demande qui n'apporte pas la bonne clé dans l'en-tête X-API-Key."""
    attendue = os.getenv("API_CLE", "")
    if not cle or not attendue or not secrets.compare_digest(cle, attendue):
        raise HTTPException(status_code=401, detail="Clé d'API absente ou incorrecte.")


app = FastAPI(
    title="API de l'indice de fragilité des communes de l'Isère",
    description="Les communes de l'Isère, leurs services essentiels, leur indice de fragilité et les indicateurs "
                "du projet, pour le tableau de bord du Département.",
    version="1.0",
    dependencies=[Depends(verifier_cle)],
)

# Les colonnes renvoyées pour une commune (le type est traduit de son numéro vers son libellé)
COLONNES_COMMUNE = """
    c.code_commune, c.nom, c.population, t.libelle AS type_commune, c.apl_medecins,
    c.latitude, c.longitude,
    c.nb_services_2020, c.nb_services_2025, c.nb_services_perdus, c.indice_fragilite, c.niveau
"""


@app.get("/", tags=["Accueil"], summary="Vérifier que l'API répond")
def accueil():
    return {"message": "Bienvenue sur l'API de l'indice de fragilité des communes de l'Isère", "documentation": "/docs"}


# 1. Une table de référence
@app.get("/services", tags=["Référentiel"], summary="Les 6 services essentiels de l'indice")
def services():
    """La liste des services essentiels pris en compte dans l'indice de fragilité."""
    return lire("SELECT id_service, nom_service FROM services ORDER BY nom_service")


# 2. Une ligne précise, ou 404
@app.get("/communes/{code_commune}", tags=["Communes"], summary="Une commune, à partir de son code INSEE")
def une_commune(code_commune: str):
    """Les services, l'indice de fragilité, le niveau et les coordonnées d'une commune (ex. 38001)."""
    resultat = lire(f"""
        SELECT {COLONNES_COMMUNE}
        FROM communes c JOIN types_commune t ON c.id_type = t.id_type
        WHERE c.code_commune = :code
    """, code=code_commune)
    if not resultat:
        raise HTTPException(status_code=404, detail=f"Commune {code_commune} inconnue en Isère.")
    return resultat[0]


# 3. Des lignes filtrées : chaque filtre est facultatif
@app.get("/communes", tags=["Communes"], summary="Les communes, de la plus fragile à la moins fragile")
def communes(
    niveau: Literal["Fragile – en perte", "Fragile – sans service", "Non fragile"] | None = Query(None, description="Niveau de fragilité"),
    type_commune: Literal["Rural", "Urbain intermédiaire", "Urbain dense"] | None = Query(None, description="Type de commune"),
):
    """Toutes les communes de l'Isère, triées par indice de fragilité décroissant. Filtres facultatifs : niveau et type de commune."""
    return lire(f"""
        SELECT {COLONNES_COMMUNE}
        FROM communes c JOIN types_commune t ON c.id_type = t.id_type
        WHERE (:niveau IS NULL OR c.niveau = :niveau)
          AND (:type_commune IS NULL OR t.libelle = :type_commune)
        ORDER BY c.indice_fragilite DESC, c.population DESC
    """, niveau=niveau, type_commune=type_commune)


# 4. Les indicateurs de la fiche projet, calculés en SQL
@app.get("/kpi/population-fragile", tags=["Indicateurs"], summary="Communes et population par niveau de fragilité")
def population_fragile():
    """Pour chaque niveau : le nombre de communes, la population et la part de la population de l'Isère (en %)."""
    return lire("""
        SELECT niveau,
               COUNT(*) AS nb_communes,
               SUM(population) AS population,
               ROUND(SUM(population) / (SELECT SUM(population) FROM communes) * 100, 1) AS part_population
        FROM communes
        GROUP BY niveau
        ORDER BY part_population
    """)


@app.get("/kpi/taux-perte", tags=["Indicateurs"], summary="Taux de perte de chaque service entre 2020 et 2025")
def taux_perte():
    """Pour chaque service : les communes qui l'avaient en 2020, celles qui l'ont perdu en 2025, et le taux de perte (en %)."""
    return lire("""
        SELECT s.nom_service AS service,
               SUM(p.present_2020) AS communes_2020,
               SUM(p.present_2020 = 1 AND p.present_2025 = 0) AS communes_perte,
               ROUND(SUM(p.present_2020 = 1 AND p.present_2025 = 0) / SUM(p.present_2020) * 100, 1) AS taux_perte
        FROM presences p JOIN services s ON p.id_service = s.id_service
        GROUP BY s.nom_service
        ORDER BY taux_perte DESC
    """)