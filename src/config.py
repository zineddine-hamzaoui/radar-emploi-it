"""Paramètres du projet Radar Emploi IT."""

from pathlib import Path

# --- Dossiers ---
RACINE = Path(__file__).resolve().parent.parent
DOSSIER_BRUT = RACINE / "data" / "raw"
FICHIER_EXEMPLE = RACINE / "data" / "exemple" / "offres_exemple.json"

# --- API France Travail ---
URL_TOKEN = (
    "https://entreprise.francetravail.fr/connexion/oauth2/access_token"
    "?realm=%2Fpartenaire"
)
URL_RECHERCHE = "https://api.francetravail.io/partenaire/offresdemploi/v2/offres/search"
SCOPE = "api_offresdemploiv2 o2dsoffre"

REGION = "11"        # 11 = Île-de-France
TAILLE_PAGE = 150    # nombre maximum d'offres par appel
INDEX_MAX = 3000     # on ne va pas plus loin pour un même métier

# --- Métiers IT collectés (codes ROME) ---
# À vérifier avec le référentiel de l'API quand on aura les clés.
CODES_ROME = {
    "I1401": "Maintenance informatique et bureautique",
    "M1801": "Administration de systèmes d'information",
    "M1802": "Expertise et support en systèmes d'information",
    "M1805": "Études et développement informatique",
    "M1810": "Production et exploitation de systèmes d'information",
    "M1403": "Études et prospectives socio-économiques (data)",
}