from pydantic import BaseModel, Field
from typing import List, Dict, Optional


class Source(BaseModel):
    chunk_id: str
    text: str
    score: float
    metadata: Optional[Dict] = {}


class ConceptScore(BaseModel):
    concept: str
    score: float


class Explanation(BaseModel):
    concepts: List[ConceptScore]
    highlighted_sentences: List[str]


class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]
    explanation: Optional[Explanation] = None


class IngestResponse(BaseModel):
    message: str
    doc_id: str
    collection_name: str
    chunks_added: int


class CollectionInfo(BaseModel):
    name: str
    count: int


class HealthResponse(BaseModel):
    status: str
    chroma_connected: bool
