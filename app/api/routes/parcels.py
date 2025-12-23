# app/api/routes/parcels.py

from fastapi import APIRouter, HTTPException
from models.schemas import ParcelInput, ParcelValidationResult
from services.parcel_service import validate_parcel

router = APIRouter(prefix="/parcels", tags=["Parcels"])

@router.post("/validate", response_model=ParcelValidationResult)
def validate_parcel_endpoint(payload: ParcelInput):
    try:
        geometry_dict = payload.geometry.model_dump()
        result = validate_parcel(geometry_dict, payload.area_ha)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


