from contextlib import asynccontextmanager
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import routes_collections, routes_health, routes_ingest, routes_query
from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs(settings.chroma_persist_dir, exist_ok=True)
    os.makedirs(settings.upload_dir, exist_ok=True)
    print(f"[OK] ChromaDB persistence directory: {settings.chroma_persist_dir}")
    print(f"[OK] Upload directory: {settings.upload_dir}")
    print(f"[OK] Using LLM model: {settings.llm_model}")
    print(f"[OK] Using embedding model: {settings.embed_model}")
    print(f"[OK] Groq API key: {settings.groq_api_key[:10]}...")

    yield

    print("Shutting down...")


app = FastAPI(
    title="Explainable RAG API",
    description="A RAG system with explainability features",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_health.router, tags=["Health"])
app.include_router(routes_ingest.router, tags=["Ingestion"])
app.include_router(routes_query.router, tags=["Query"])
app.include_router(routes_collections.router, tags=["Collections"])


@app.get("/")
async def root():
    return {
        "message": "Explainable RAG API",
        "docs": "/docs",
        "health": "/health",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
