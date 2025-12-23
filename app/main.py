
from fastapi import FastAPI
from core.config import settings
from api.routes.parcels import router as parcels_router
from api.routes.analysis import router as analysis_router

app = FastAPI(
    title="EUDR GeoAI API",
    description="API de vérification de conformité EUDR basée sur l'analyse satellite",
    version="0.1.0"
)

app.include_router(parcels_router)
app.include_router(analysis_router)

@app.get("/", tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "service": "EUDR GeoAI",
        "version": "0.1.0"
    }