# Architecture Overview - Explainable RAG System

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Frontend (React)                         │
│                      http://localhost:5173                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ ChatWindow   │  │ SourcePanel  │  │ ExplainPanel │          │
│  │              │  │              │  │              │          │
│  │ - Messages   │  │ - Chunks     │  │ - Concepts   │          │
│  │ - Input      │  │ - Scores     │  │ - Highlights │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                   │
│  ┌──────────────┐                                                │
│  │ UploadModal  │                                                │
│  │              │                                                │
│  │ - Drag/Drop  │                                                │
│  │ - Progress   │                                                │
│  └──────────────┘                                                │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │              API Client (axios)                          │   │
│  │  - query()  - ingest()  - listCollections()            │   │
│  └─────────────────────────────────────────────────────────┘   │
└───────────────────────────┬─────────────────────────────────────┘
                            │ HTTP/JSON
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                      Backend (FastAPI)                           │
│                    http://localhost:8000                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    API Routes                            │   │
│  │                                                           │   │
│  │  GET  /health              - Health check                │   │
│  │  POST /api/ingest          - Upload PDF                  │   │
│  │  POST /api/query           - Ask question                │   │
│  │  GET  /api/collections     - List collections            │   │
│  │  DEL  /api/collections/:id - Delete collection           │   │
│  └─────────────────────────────────────────────────────────┘   │
│                            │                                     │
│  ┌─────────────────────────▼─────────────────────────────┐     │
│  │                    Services Layer                       │     │
│  │                                                          │     │
│  │  ┌──────────────────┐  ┌──────────────────┐           │     │
│  │  │ Ingestion        │  │ RAG              │           │     │
│  │  │                  │  │                  │           │     │
│  │  │ - Parse PDF      │  │ - Embed Query    │           │     │
│  │  │ - Chunk Text     │  │ - Retrieve       │           │     │
│  │  │ - Embed Chunks   │  │ - Build Prompt   │           │     │
│  │  │ - Store          │  │ - Generate       │           │     │
│  │  └──────────────────┘  └──────────────────┘           │     │
│  │                                                          │     │
│  │  ┌──────────────────────────────────────────┐          │     │
│  │  │ Explainability                            │          │     │
│  │  │                                            │          │     │
│  │  │ - Extract Concepts                        │          │     │
│  │  │ - Compute Scores                          │          │     │
│  │  │ - Highlight Sentences                     │          │     │
│  │  └──────────────────────────────────────────┘          │     │
│  └──────────────────────────────────────────────────────┘     │
│                            │                                     │
│  ┌─────────────────────────▼─────────────────────────────┐     │
│  │                    Utilities                            │     │
│  │                                                          │     │
│  │  - Tokenizer (tiktoken)                                │     │
│  │  - File Handler                                         │     │
│  └──────────────────────────────────────────────────────┘     │
└───────────────────────────┬─────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌───────────────┐  ┌────────────────┐  ┌────────────────┐
│   ChromaDB    │  │  OpenAI API    │  │  File System   │
│               │  │                │  │                │
│ - Embeddings  │  │ - Embeddings   │  │ - Uploads      │
│ - Collections │  │ - GPT-4o-mini  │  │ - Chroma Data  │
│ - Cosine Sim  │  │                │  │                │
└───────────────┘  └────────────────┘  └────────────────┘
```

## Data Flow

### 1. Document Ingestion Flow

```
User uploads PDF
       │
       ▼
┌─────────────────┐
│ Frontend        │
│ UploadModal     │
└────────┬────────┘
         │ POST /api/ingest
         │ (multipart/form-data)
         ▼
┌─────────────────┐
│ Backend         │
│ routes_ingest   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ File Handler    │
│ Save to disk    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Ingestion       │
│ Service         │
└────────┬────────┘
         │
         ├─► Parse PDF (pypdf)
         │   Extract text per page
         │
         ├─► Chunk Text (tiktoken)
         │   500 tokens, 80 overlap
         │
         ├─► Embed Chunks (OpenAI)
         │   text-embedding-3-small
         │
         └─► Store in ChromaDB
             With metadata:
             - doc_id
             - source
             - page
             - chunk_id
```

### 2. Query Flow

```
User asks question
       │
       ▼
┌─────────────────┐
│ Frontend        │
│ useQuery hook   │
└────────┬────────┘
         │ POST /api/query
         │ {"query": "...", "top_k": 4}
         ▼
┌─────────────────┐
│ Backend         │
│ routes_query    │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────────────────┐
│ RAG Service                                      │
│                                                   │
│  1. Embed Query                                  │
│     └─► OpenAI text-embedding-3-small           │
│                                                   │
│  2. Retrieve Chunks                              │
│     └─► ChromaDB cosine similarity search       │
│         Returns top 4 chunks with scores         │
│                                                   │
│  3. Build Prompt                                 │
│     └─► Combine chunks + query                  │
│         Add strict instructions:                 │
│         "Answer ONLY from context"               │
│                                                   │
│  4. Generate Answer                              │
│     └─► OpenAI gpt-4o-mini                      │
│         Temperature: 0.3                         │
│                                                   │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ Explainability Service                           │
│                                                   │
│  1. Extract Concepts                             │
│     └─► LLM extracts 3-5 key concepts           │
│                                                   │
│  2. Compute Scores                               │
│     └─► Embed concepts                          │
│     └─► Cosine similarity with chunks           │
│                                                   │
│  3. Highlight Sentences                          │
│     └─► Extract key sentences from answer       │
│                                                   │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ Response                                         │
│                                                   │
│ {                                                │
│   "answer": "...",                               │
│   "sources": [                                   │
│     {                                            │
│       "chunk_id": "...",                         │
│       "text": "...",                             │
│       "score": 0.89,                             │
│       "metadata": {...}                          │
│     }                                            │
│   ],                                             │
│   "explanation": {                               │
│     "concepts": [...],                           │
│     "highlighted_sentences": [...]               │
│   }                                              │
│ }                                                │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ Frontend Display                                 │
│                                                   │
│  - Answer in MessageBubble                       │
│  - Sources in SourcePanel                        │
│  - Explanation in ExplainPanel                   │
│  - Confidence badges                             │
└─────────────────────────────────────────────────┘
```

## Component Interactions

### Backend Components

```
┌──────────────┐
│   main.py    │  FastAPI app + CORS + lifespan
└──────┬───────┘
       │
       ├─► routes_health.py     (GET /health)
       ├─► routes_ingest.py     (POST /api/ingest)
       ├─► routes_query.py      (POST /api/query)
       └─► routes_collections.py (GET/DELETE collections)
              │
              ├─► ingestion.py
              │   ├─► tokenizer.py
              │   ├─► file_handler.py
              │   └─► chroma_client.py
              │
              ├─► rag.py
              │   └─► chroma_client.py
              │
              └─► explainability.py
```

### Frontend Components

```
┌──────────────┐
│   App.tsx    │  Main application
└──────┬───────┘
       │
       ├─► ChatWindow.tsx
       │   └─► MessageBubble.tsx
       │       └─► Source links
       │
       ├─► SourcePanel.tsx
       │   └─► ConfidenceBadge.tsx
       │
       ├─► ExplainPanel.tsx
       │   └─► ConfidenceBadge.tsx
       │
       └─► UploadModal.tsx
              │
              └─► useIngest.ts
                  └─► client.ts (API)
```

## Technology Stack

### Backend
- **Framework:** FastAPI 0.115.0
- **Server:** Uvicorn
- **Vector DB:** ChromaDB 0.5.23
- **LLM:** OpenAI GPT-4o-mini
- **Embeddings:** OpenAI text-embedding-3-small
- **PDF Parser:** pypdf 5.1.0
- **Tokenizer:** tiktoken 0.8.0
- **Validation:** Pydantic 2.9.2

### Frontend
- **Framework:** React 18
- **Language:** TypeScript
- **Build Tool:** Vite 5
- **HTTP Client:** Axios
- **Styling:** CSS

### Infrastructure
- **Containerization:** Docker + Docker Compose
- **Storage:** File system (ChromaDB persistence)

## Key Design Decisions

### 1. Token-Based Chunking
- **Why:** More accurate than character-based chunking
- **Benefit:** Respects model's token limits
- **Implementation:** tiktoken library

### 2. Persistent ChromaDB
- **Why:** Data survives server restarts
- **Benefit:** No need to re-ingest documents
- **Implementation:** PersistentClient with local directory

### 3. Strict Prompt Instructions
- **Why:** Prevent hallucination
- **Benefit:** Answers only from provided context
- **Implementation:** System prompt + user instructions

### 4. Page-Level Metadata
- **Why:** Better source attribution
- **Benefit:** Users can find exact page in PDF
- **Implementation:** Parse PDF page-by-page

### 5. Explainability Layer
- **Why:** Build trust in AI answers
- **Benefit:** Users understand why answer was given
- **Implementation:** Concept extraction + similarity scoring

### 6. Modular Architecture
- **Why:** Easy to maintain and extend
- **Benefit:** Each component has single responsibility
- **Implementation:** Separate services, routes, utilities

## Scalability Considerations

### Current Design
- Single server deployment
- Local file storage
- In-memory processing

### Future Enhancements
- [ ] Distributed ChromaDB
- [ ] Redis caching for embeddings
- [ ] Async processing with Celery
- [ ] S3 storage for PDFs
- [ ] Load balancing
- [ ] Rate limiting
- [ ] Authentication/Authorization
- [ ] Multi-tenancy

## Security Considerations

### Implemented
- ✅ Environment variable for API keys
- ✅ CORS configuration
- ✅ File type validation (PDF only)
- ✅ Temporary file cleanup

### Recommended Additions
- [ ] API key authentication
- [ ] Rate limiting
- [ ] File size limits
- [ ] Input sanitization
- [ ] HTTPS in production
- [ ] User authentication
- [ ] Access control per collection

## Performance Characteristics

### Ingestion
- **Speed:** ~2-5 seconds per page
- **Bottleneck:** OpenAI API calls for embeddings
- **Optimization:** Batch embedding requests

### Query
- **Speed:** ~2-4 seconds per query
- **Bottleneck:** LLM generation
- **Optimization:** Cache common queries

### Storage
- **ChromaDB:** Efficient cosine similarity search
- **Disk:** Minimal (embeddings + metadata)
- **Memory:** Scales with collection size

## Monitoring & Debugging

### Logs
- FastAPI access logs
- Application logs (print statements)
- Error traces with stack traces

### Health Checks
- `/health` endpoint
- ChromaDB connection status

### Testing
- `test_api.py` for endpoint testing
- Unit test placeholders in `tests/`

## Development Workflow

```
1. Edit code
2. Server auto-reloads (--reload flag)
3. Test in browser or with test_api.py
4. Check logs in terminal
5. Iterate
```

## Deployment Options

### Local Development
```bash
# Backend
uvicorn app.main:app --reload

# Frontend
npm run dev
```

### Docker
```bash
docker-compose up --build
```

### Production (Example)
```bash
# Backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4

# Frontend
npm run build
# Serve dist/ with nginx or similar
```

## API Response Times

- **Health Check:** < 100ms
- **Ingest (10 pages):** ~20-30 seconds
- **Query:** ~2-4 seconds
- **List Collections:** < 100ms

## Resource Requirements

### Minimum
- **RAM:** 2GB
- **CPU:** 2 cores
- **Disk:** 1GB (for ChromaDB)

### Recommended
- **RAM:** 4GB+
- **CPU:** 4 cores
- **Disk:** 10GB+
- **Network:** Stable internet (OpenAI API)
