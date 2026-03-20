from pydantic import BaseModel, Field
from typing import Optional


class IngestRequest(BaseModel):
    collection_name: Optional[str] = Field(default="default", description="ChromaDB collection name")


class QueryRequest(BaseModel):
    query: str = Field(..., description="User question to ask the RAG system")
    collection_name: Optional[str] = Field(default="default", description="ChromaDB collection to query")
    top_k: Optional[int] = Field(default=4, description="Number of chunks to retrieve")
