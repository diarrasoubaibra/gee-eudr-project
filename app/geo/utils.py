from shapely.geometry import shape, mapping

def buffer_geometry(geometry: dict, meters: float = 20.0) -> dict:
    """Buffer en mètres approximatif (pour Points surtout)"""
    geom = shape(geometry)
    # Conversion approx degrees → meters (près équateur CI)
    deg_buffer = meters / 111320
    buffered = geom.buffer(deg_buffer)
    return mapping(buffered)