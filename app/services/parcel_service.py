from typing import Optional
from geo.area import calculate_area_ha
from geo.validators import validate_geometry
from core.constants import MAX_POINT_AREA_HA

def validate_parcel(geometry: dict, provided_area_ha: Optional[float] = None) -> dict:
    geom_type = validate_geometry(geometry)

    if geom_type == "Polygon":
        area_ha = calculate_area_ha(geometry)
    elif geom_type == "Point":
        if provided_area_ha is None:
            raise ValueError("Pour un Point, veuillez fournir area_ha (estimation de la superficie).")
        area_ha = provided_area_ha
    else:
        raise ValueError("Type de géométrie invalide.")

    is_valid = True
    eudr_risk = False
    message = "Parcelle conforme sur le plan géométrique"

    if geom_type == "Point":
        if area_ha >= MAX_POINT_AREA_HA:
            is_valid = False
            message = "Point non autorisé pour parcelle ≥ 4 ha (EUDR exige Polygon)."
        else:
            eudr_risk = True
            message = "Point accepté mais parcelle à risque EUDR (précision insuffisante)."
    elif geom_type == "Polygon":
        if area_ha < MAX_POINT_AREA_HA:
            eudr_risk = True
            message = "Polygone < 4 ha, précision à vérifier."

    return {
        "geometry_type": geom_type,
        "area_ha": area_ha,
        "is_valid": is_valid,
        "eudr_risk": eudr_risk,
        "message": message
    }


