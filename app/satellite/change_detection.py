# app/satellite/change_detection.py

import ee
from datetime import datetime, timedelta
from services.satellite_service import get_median_indices
from core.constants import EUDR_CUTOFF_DATE # "2020-12-31"

def detect_change(geometry: dict) -> ee.Image:
    pre_start = "2018-01-01"
    pre_end = EUDR_CUTOFF_DATE  # "2020-12-31"

    cutoff_date = datetime.strptime(EUDR_CUTOFF_DATE, '%Y-%m-%d')
    post_start = (cutoff_date + timedelta(days=1)).strftime('%Y-%m-%d')
    post_end = datetime.today().strftime('%Y-%m-%d')

    pre = get_median_indices(geometry, pre_start, pre_end)
    post = get_median_indices(geometry, post_start, post_end)

    ndvi_diff = post.select("NDVI").subtract(pre.select("NDVI")).rename("NDVI_DIFF")
    nbr_diff = post.select("NBR").subtract(pre.select("NBR")).rename("NBR_DIFF")

    return ndvi_diff.addBands(nbr_diff)