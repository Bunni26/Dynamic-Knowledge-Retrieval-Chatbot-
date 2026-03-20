"""
Simple test script to verify the API endpoints
Run this after starting the server with: uvicorn app.main:app --reload
"""
import requests
import json
from pathlib import Path

BASE_URL = "http://localhost:8000"


def test_health():
    """Test health endpoint"""
    print("\n=== Testing Health Endpoint ===")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200


def test_ingest(pdf_path: str):
    """Test document ingestion"""
    print("\n=== Testing Ingest Endpoint ===")
    
    if not Path(pdf_path).exists():
        print(f"Error: PDF file not found at {pdf_path}")
        return None
    
    with open(pdf_path, 'rb') as f:
        files = {'file': (Path(pdf_path).name, f, 'application/pdf')}
        data = {'collection_name': 'test_collection'}
        
        response = requests.post(f"{BASE_URL}/api/ingest", files=files, data=data)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2)}")
            return result.get('doc_id')
        else:
            print(f"Error: {response.text}")
            return None


def test_query(query: str, collection_name: str = "test_collection"):
    """Test query endpoint"""
    print("\n=== Testing Query Endpoint ===")
    print(f"Query: {query}")
    
    payload = {
        "query": query,
        "collection_name": collection_name,
        "top_k": 4
    }
    
    response = requests.post(f"{BASE_URL}/api/query", json=payload)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\nAnswer: {result['answer']}")
        print(f"\nNumber of sources: {len(result['sources'])}")
        
        for i, source in enumerate(result['sources'], 1):
            print(f"\n--- Source {i} ---")
            print(f"Score: {source['score']:.4f}")
            print(f"Metadata: {source['metadata']}")
            print(f"Text preview: {source['text'][:200]}...")
        
        if result.get('explanation'):
            print("\n--- Explanation ---")
            print("Key Concepts:")
            for concept in result['explanation']['concepts']:
                print(f"  - {concept['concept']}: {concept['score']:.4f}")
            
            print("\nHighlighted Sentences:")
            for sentence in result['explanation']['highlighted_sentences']:
                print(f"  - {sentence}")
    else:
        print(f"Error: {response.text}")


def test_collections():
    """Test collections endpoint"""
    print("\n=== Testing Collections Endpoint ===")
    response = requests.get(f"{BASE_URL}/api/collections")
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        collections = response.json()
        print(f"Collections: {json.dumps(collections, indent=2)}")
        return collections
    else:
        print(f"Error: {response.text}")
        return []


if __name__ == "__main__":
    print("=" * 60)
    print("RAG API Test Suite")
    print("=" * 60)
    
    # Test 1: Health check
    if not test_health():
        print("\n❌ Health check failed. Make sure the server is running.")
        exit(1)
    
    print("\n✅ Health check passed")
    
    # Test 2: List collections
    test_collections()
    
    # Test 3: Ingest a document (you need to provide a PDF path)
    pdf_path = input("\nEnter path to a PDF file to test ingestion (or press Enter to skip): ").strip()
    
    if pdf_path:
        doc_id = test_ingest(pdf_path)
        
        if doc_id:
            print(f"\n✅ Document ingested successfully with ID: {doc_id}")
            
            # Test 4: Query the document
            query = input("\nEnter a question about the document: ").strip()
            if query:
                test_query(query)
        else:
            print("\n❌ Document ingestion failed")
    else:
        print("\n⏭️  Skipping ingestion test")
        
        # Still test query with default collection
        test_query("What is this about?", "default")
    
    print("\n" + "=" * 60)
    print("Test suite completed")
    print("=" * 60)
