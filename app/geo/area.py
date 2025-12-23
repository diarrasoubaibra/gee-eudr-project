import geopandas as gpd
from shapely.geometry import shape

def calculate_area_ha(geometry: dict) -> float:
    gdf = gpd.GeoDataFrame(
        geometry=[shape(geometry)],
        crs="EPSG:4326"
    )

    # Projection métrique (World Mercator)
    gdf = gdf.to_crs(epsg=3857)

    area_m2 = gdf.area.iloc[0]
    return round(area_m2 / 10_000, 6)

