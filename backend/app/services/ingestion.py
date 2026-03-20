from pathlib import Path
from typing import List, Dict
import uuid
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

from app.config import settings
from app.db.chroma_client import chroma_client
from app.utils.tokenizer import chunk_text_by_tokens


# Initialize embedding model
embedding_model = SentenceTransformer(settings.embed_model)


def parse_pdf(file_path: Path) -> List[Dict[str, any]]:
    """Parse PDF and return list of pages with text and page numbers"""
    reader = PdfReader(file_path)
    pages = []
    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text.strip():
            pages.append({
                "text": text,
                "page_number": page_num
            })
    return pages


def chunk_document(text: str) -> List[str]:
    return chunk_text_by_tokens(
        text,
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
        model=settings.llm_model
    )


def embed_text(text: str) -> List[float]:
    embedding = embedding_model.encode(text)
    return embedding.tolist()


def ingest_document(file_path: Path, collection_name: str = "default") -> Dict[str, any]:
    """Ingest PDF document with page-level metadata"""
    doc_id = str(uuid.uuid4())
    pages = parse_pdf(file_path)
    
    collection = chroma_client.get_or_create_collection(collection_name)
    
    all_chunk_ids = []
    all_embeddings = []
    all_chunks = []
    all_metadata = []
    
    chunk_counter = 0
    
    for page_data in pages:
        page_text = page_data["text"]
        page_number = page_data["page_number"]
        
        chunks = chunk_document(page_text)
        
        for chunk in chunks:
            chunk_id = str(uuid.uuid4())
            embedding = embed_text(chunk)
            
            all_chunk_ids.append(chunk_id)
            all_embeddings.append(embedding)
            all_chunks.append(chunk)
            all_metadata.append({
                "doc_id": doc_id,
                "source": file_path.name,
                "page": page_number,
                "chunk_id": chunk_counter
            })
            chunk_counter += 1
    
    if all_chunk_ids:
        collection.add(
            ids=all_chunk_ids,
            embeddings=all_embeddings,
            documents=all_chunks,
            metadatas=all_metadata
        )
    
    return {
        "doc_id": doc_id,
        "chunks_created": len(all_chunk_ids)
    }
