import chromadb
from chromadb.config import Settings as ChromaSettings
from app.config import settings
import os


class ChromaDBClient:
    def __init__(self):
        os.makedirs(settings.chroma_persist_dir, exist_ok=True)
        self.client = chromadb.PersistentClient(
            path=settings.chroma_persist_dir,
            settings=ChromaSettings(anonymized_telemetry=False)
        )
    
    def get_or_create_collection(self, collection_name: str):
        return self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def get_collection(self, collection_name: str):
        try:
            return self.client.get_collection(name=collection_name)
        except Exception:
            return None
    
    def list_collections(self):
        return self.client.list_collections()
    
    def delete_collection(self, collection_name: str):
        try:
            self.client.delete_collection(name=collection_name)
            return True
        except Exception:
            return False


chroma_client = ChromaDBClient()
