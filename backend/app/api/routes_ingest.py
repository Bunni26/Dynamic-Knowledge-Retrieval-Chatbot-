from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional

from app.models.response import IngestResponse
from app.services.ingestion import ingest_document
from app.utils.file_handler import save_upload_file, cleanup_file


router = APIRouter()


@router.post("/api/ingest", response_model=IngestResponse)
async def ingest_file(
    file: UploadFile = File(...),
    collection_name: Optional[str] = Form(default="default")
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    file_path = None
    try:
        file_path = await save_upload_file(file)
        result = ingest_document(file_path, collection_name)
        
        return IngestResponse(
            message=f"Successfully ingested {file.filename}",
            doc_id=result["doc_id"],
            collection_name=collection_name,
            chunks_added=result["chunks_created"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")
    finally:
        if file_path:
            cleanup_file(file_path)
