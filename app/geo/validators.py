from shapely.geometry import shape

def validate_geometry(geometry: dict) -> str:
    print("Géométrie reçue pour validation:", geometry)
    try:
        geom = shape(geometry)
    except Exception:
        raise ValueError("Géométrie GeoJSON invalide")

    if not geom.is_valid:
        raise ValueError("Géométrie non valide")

    if geom.geom_type not in ["Point", "Polygon"]:
        raise ValueError("Seuls Point et Polygon sont acceptés")

    return geom.geom_type
