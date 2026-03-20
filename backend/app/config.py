from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
import os
from dotenv import load_dotenv

# Load .env file explicitly
load_dotenv()

# Debug: Print API key status
print("DEBUG - GROQ_API_KEY from os.getenv:", os.getenv("GROQ_API_KEY")[:20] if os.getenv("GROQ_API_KEY") else "NOT FOUND")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # Groq
    groq_api_key: str
    llm_model: str = "llama3-8b-8192"
    
    # Embeddings
    embed_model: str = "all-MiniLM-L6-v2"
    
    # ChromaDB
    chroma_persist_dir: str = "./chroma_data"
    chroma_collection: str = "default"
    
    # File handling
    upload_dir: str = "./uploads"
    
    # CORS
    cors_origins: str = "http://localhost:5173"
    
    # RAG parameters
    top_k: int = 4
    chunk_size: int = 500
    chunk_overlap: int = 80
    
    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]


settings = Settings()

# Validate and debug
print(f"DEBUG - Settings loaded. API key starts with: {settings.groq_api_key[:20] if settings.groq_api_key else 'EMPTY'}")

if not settings.groq_api_key or settings.groq_api_key == "your-groq-api-key-here":
    raise ValueError("GROQ_API_KEY is missing in .env")
