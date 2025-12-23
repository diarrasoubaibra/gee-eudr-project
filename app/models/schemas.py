from pydantic import BaseModel
from typing import Optional
from typing import List, Union, Literal

class PointGeometry(BaseModel):
    type: Literal["Point"] = "Point"
    coordinates: List[float]

class PolygonGeometry(BaseModel):
    type: Literal["Polygon"] = "Polygon"
    coordinates: List[List[List[float]]]

Geometry = Union[PointGeometry, PolygonGeometry]

class ParcelInput(BaseModel):
    geometry: Geometry
    area_ha: Optional[float] = None

class ParcelValidationResult(BaseModel):
    geometry_type: str
    area_ha: float
    is_valid: bool
    eudr_risk: bool
    message: str

class EUDRDecision(BaseModel):
    parcel_area_ha: float
    geometry_type: str
    ndvi_diff: Optional[float]
    nbr_diff: Optional[float]
    deforestation_detected: bool
    eudr_status: str
    confidence: float
    explanation: str