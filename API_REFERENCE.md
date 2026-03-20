# API Reference - Explainable RAG

Base URL: `http://localhost:8000`

## Health Check

### GET /health
Check if the API and ChromaDB are running.

**Response:**
```json
{
  "status": "healthy",
  "chroma_connected": true
}
```

## Document Ingestion

### POST /api/ingest
Upload and process a PDF document.

**Request:**
- Content-Type: `multipart/form-data`
- Body:
  - `file`: PDF file (required)
  - `collection_name`: string (optional, default: "default")

**Example (curl):**
```bash
curl -X POST http://localhost:8000/api/ingest \
  -F "file=@document.pdf" \
  -F "collection_name=my_docs"
```

**Example (Python):**
```python
import requests

with open('document.pdf', 'rb') as f:
    files = {'file': ('document.pdf', f, 'application/pdf')}
    data = {'collection_name': 'my_docs'}
    response = requests.post('http://localhost:8000/api/ingest', 
                           files=files, data=data)
    print(response.json())
```

**Response:**
```json
{
  "message": "Successfully ingested document.pdf",
  "doc_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "collection_name": "my_docs",
  "chunks_added": 42
}
```

## Query

### POST /api/query
Ask a question about the ingested documents.

**Request:**
```json
{
  "query": "What is the main topic of the document?",
  "collection_name": "my_docs",
  "top_k": 4
}
```

**Parameters:**
- `query` (string, required): The question to ask
- `collection_name` (string, optional): Collection to query (default: "default")
- `top_k` (integer, optional): Number of chunks to retrieve (default: 4)

**Example (curl):**
```bash
curl -X POST http://localhost:8000/api/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is machine learning?",
    "collection_name": "my_docs",
    "top_k": 4
  }'
```

**Example (Python):**
```python
import requests

payload = {
    "query": "What is machine learning?",
    "collection_name": "my_docs",
    "top_k": 4
}

response = requests.post('http://localhost:8000/api/query', json=payload)
result = response.json()

print(f"Answer: {result['answer']}")
print(f"Sources: {len(result['sources'])}")
```

**Response:**
```json
{
  "answer": "Machine learning is a subset of artificial intelligence...",
  "sources": [
    {
      "chunk_id": "abc123",
      "text": "Machine learning is a method of data analysis...",
      "score": 0.89,
      "metadata": {
        "doc_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        "source": "document.pdf",
        "page": 5,
        "chunk_id": 12
      }
    }
  ],
  "explanation": {
    "concepts": [
      {
        "concept": "machine learning",
        "score": 0.92
      },
      {
        "concept": "artificial intelligence",
        "score": 0.85
      }
    ],
    "highlighted_sentences": [
      "Machine learning is a subset of artificial intelligence.",
      "It enables computers to learn from data without explicit programming."
    ]
  }
}
```

## Collection Management

### GET /api/collections
List all available collections.

**Example:**
```bash
curl http://localhost:8000/api/collections
```

**Response:**
```json
[
  {
    "name": "default",
    "count": 150
  },
  {
    "name": "my_docs",
    "count": 42
  }
]
```

### DELETE /api/collections/{collection_name}
Delete a collection and all its documents.

**Example:**
```bash
curl -X DELETE http://localhost:8000/api/collections/my_docs
```

**Response:**
```json
{
  "message": "Collection 'my_docs' deleted successfully"
}
```

## Response Models

### Source
```typescript
{
  chunk_id: string;      // Unique chunk identifier
  text: string;          // Chunk text content
  score: number;         // Similarity score (0-1)
  metadata: {
    doc_id: string;      // Document identifier
    source: string;      // Filename
    page: number;        // Page number
    chunk_id: number;    // Sequential chunk number
  }
}
```

### ConceptScore
```typescript
{
  concept: string;       // Extracted concept/keyword
  score: number;         // Relevance score (0-1)
}
```

### Explanation
```typescript
{
  concepts: ConceptScore[];           // Key concepts with scores
  highlighted_sentences: string[];    // Important sentences from answer
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Only PDF files are supported"
}
```

### 404 Not Found
```json
{
  "detail": "Collection 'my_docs' not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Query failed: [error message]"
}
```

## Rate Limits

No rate limits currently implemented. Be mindful of OpenAI API rate limits.

## Best Practices

1. **Chunking**: Documents are automatically chunked into 500-token segments with 80-token overlap
2. **Collection Names**: Use descriptive names (alphanumeric + underscores)
3. **Top K**: Start with 4 chunks, adjust based on document complexity
4. **Query Format**: Ask specific questions for better results
5. **Context**: The model only answers from provided context - no external knowledge

## Example Workflow

```python
import requests

BASE_URL = "http://localhost:8000"

# 1. Check health
health = requests.get(f"{BASE_URL}/health").json()
print(f"Status: {health['status']}")

# 2. Upload document
with open('research_paper.pdf', 'rb') as f:
    files = {'file': ('research_paper.pdf', f, 'application/pdf')}
    data = {'collection_name': 'research'}
    result = requests.post(f"{BASE_URL}/api/ingest", files=files, data=data).json()
    print(f"Uploaded: {result['chunks_added']} chunks")

# 3. Query the document
query = {
    "query": "What is the main finding?",
    "collection_name": "research",
    "top_k": 4
}
response = requests.post(f"{BASE_URL}/api/query", json=query).json()

# 4. Display results
print(f"\nAnswer: {response['answer']}\n")
print("Sources:")
for i, source in enumerate(response['sources'], 1):
    print(f"{i}. Page {source['metadata']['page']}: {source['text'][:100]}...")

print("\nKey Concepts:")
for concept in response['explanation']['concepts']:
    print(f"- {concept['concept']}: {concept['score']:.2%}")
```

## Interactive API Documentation

Visit `http://localhost:8000/docs` for interactive Swagger UI documentation where you can test all endpoints directly in your browser.
