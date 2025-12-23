from fastapi import APIRouter, HTTPException
from models.schemas import ParcelInput, EUDRDecision
from services.parcel_service import validate_parcel
from services.eudr_service import decide_eudr_compliance
from services.eudr_service import compute_deforestation_stats

router = APIRouter(prefix="/analysis", tags=["EUDR Analysis"])

@router.post("/eudr", response_model=EUDRDecision)
def analyze_eudr(payload: ParcelInput):
    try:
        geometry_dict = payload.geometry.model_dump()
        parcel = validate_parcel(geometry_dict, payload.area_ha)

        spectral_stats = compute_deforestation_stats(geometry_dict)

        decision = decide_eudr_compliance(
            geometry_type=parcel["geometry_type"],
            area_ha=parcel["area_ha"],
            spectral_stats=spectral_stats
        )

        return {
            "parcel_area_ha": parcel["area_ha"],
            "geometry_type": parcel["geometry_type"],
            "ndvi_diff": spectral_stats.get("NDVI_DIFF"),
            "nbr_diff": spectral_stats.get("NBR_DIFF"),
            **decision
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
