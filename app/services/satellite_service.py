# app/services/satellite_service.py

import ee
from datetime import datetime
from satellite.gee_client import init_gee
from satellite.indices import add_ndvi, add_nbr

EUDR_CUTOFF_DATE = "2020-12-31"

def get_sentinel2_collection(geometry: dict, start_date: str, end_date: str):
    init_gee()

    region = ee.Geometry(geometry)

    collection = (
        ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
        .filterBounds(region)
        .filterDate(start_date, end_date)
        .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 20))
        .map(add_ndvi)
        .map(add_nbr)
    )

    return collection


def get_median_indices(geometry: dict, start_date: str, end_date: str):
    collection = get_sentinel2_collection(geometry, start_date, end_date)
    image = collection.median().clip(ee.Geometry(geometry))
    return image.select(["NDVI", "NBR"])
