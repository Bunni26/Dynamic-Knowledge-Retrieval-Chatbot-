from fastapi import APIRouter

from app.models.response import HealthResponse
from app.db.chroma_client import chroma_client


router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    chroma_connected = False
    try:
        chroma_client.list_collections()
        chroma_connected = True
    except Exception:
        pass
    
    return HealthResponse(
        status="healthy" if chroma_connected else "degraded",
        chroma_connected=chroma_connected
    )
