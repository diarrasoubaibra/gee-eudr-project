import ee
from dotenv import load_dotenv
import os

load_dotenv()

def init_gee():
    try:
        project_id = os.getenv("GEE_PROJECT_ID")
        if project_id:
            ee.Initialize(project=project_id)
        else:
            print("Projet non trouvé")
        print("Earth Engine initialisé avec succès !")
    except Exception as e:
        if "no project found" in str(e):
            print("Erreur : Project ID manquant. Ajoute GEE_PROJECT_ID en variable d'env")
        ee.Authenticate()
        ee.Initialize(project=os.getenv("GEE_PROJECT_ID"))