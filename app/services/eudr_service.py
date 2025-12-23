import ee
from geo.utils import buffer_geometry
from satellite.change_detection import detect_change
from core.constants import (
    MAX_POINT_AREA_HA,
    NDVI_DEFORESTATION_THRESHOLD,
    NBR_DEFORESTATION_THRESHOLD,
    STATUS_CONFORME,
    STATUS_NON_CONFORME,
    STATUS_A_RISQUE
)

def compute_deforestation_stats(geometry: dict):
    if geometry['type'] == 'Point':
        geometry = buffer_geometry(geometry, meters=30)

    image = detect_change(geometry)
    region = ee.Geometry(geometry)

    stats = image.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=region,
        scale=10,
        maxPixels=1e9
    ).getInfo()

    return stats


def decide_eudr_compliance(
    geometry_type: str,
    area_ha: float,
    spectral_stats: dict
) -> dict:

    ndvi_diff = spectral_stats.get("NDVI_DIFF")
    nbr_diff = spectral_stats.get("NBR_DIFF")

    deforestation = False
    reasons = []

    # 1. Détection déforestation
    if ndvi_diff is not None and ndvi_diff < NDVI_DEFORESTATION_THRESHOLD:
        deforestation = True
        reasons.append("Baisse significative du NDVI après 2020")

    if nbr_diff is not None and nbr_diff < NBR_DEFORESTATION_THRESHOLD:
        deforestation = True
        reasons.append("Baisse significative du NBR (brûlis / dégradation)")

    # 2. Règles géométriques
    if geometry_type == "Point" and area_ha >= MAX_POINT_AREA_HA:
        return {
            "eudr_status": STATUS_NON_CONFORME,
            "deforestation_detected": deforestation,
            "confidence": 0.95,
            "explanation": "Point GPS non autorisé pour une parcelle ≥ 4 ha"
        }

    # 3. Décision finale
    if deforestation:
        return {
            "eudr_status": STATUS_NON_CONFORME,
            "deforestation_detected": True,
            "confidence": 0.92,
            "explanation": "; ".join(reasons)
        }

    if geometry_type == "Point":
        return {
            "eudr_status": STATUS_A_RISQUE,
            "deforestation_detected": False,
            "confidence": 0.75,
            "explanation": "Point GPS accepté mais précision géographique insuffisante"
        }

    return {
        "eudr_status": STATUS_CONFORME,
        "deforestation_detected": False,
        "confidence": 0.90,
        "explanation": "Aucune déforestation détectée après 2020"
    }



