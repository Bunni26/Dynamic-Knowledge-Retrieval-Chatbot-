from fastapi import APIRouter, HTTPException
from typing import List

from app.models.response import CollectionInfo
from app.db.chroma_client import chroma_client


router = APIRouter()


@router.get("/api/collections", response_model=List[CollectionInfo])
async def list_collections():
    try:
        collections = chroma_client.list_collections()
        return [
            CollectionInfo(name=col.name, count=col.count())
            for col in collections
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list collections: {str(e)}")


@router.delete("/api/collections/{collection_name}")
async def delete_collection(collection_name: str):
    try:
        success = chroma_client.delete_collection(collection_name)
        if success:
            return {"message": f"Collection '{collection_name}' deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail=f"Collection '{collection_name}' not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete collection: {str(e)}")
