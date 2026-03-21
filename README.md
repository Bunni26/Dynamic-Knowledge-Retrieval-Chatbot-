# Explainable RAG System

A Retrieval-Augmented Generation (RAG) system with explainability features, built with FastAPI and React.


Demo Link : https://youtu.be/jcRiW3WhrgY

## Features

- **Document Ingestion**: Upload and process PDF documents
- **Semantic Search**: Query documents using natural language
- **Answer Generation**: Generate answers using OpenAI's GPT models
- **Explainability**: 
  - Concept extraction and scoring
  - Source attribution with confidence scores
  - Highlighted key sentences
- **Collection Management**: Organize documents into collections

## Architecture

### Backend (FastAPI)
- **API Routes**: RESTful endpoints for ingestion, querying, and collection management
- **Services**: Modular services for ingestion, RAG, and explainability
- **Vector Store**: ChromaDB for semantic search
- **Embeddings**: OpenAI text-embedding-3-small
- **LLM**: OpenAI gpt-4o-mini

### Frontend (React + TypeScript)
- **Chat Interface**: Interactive Q&A interface
- **Source Panel**: View retrieved chunks with scores
- **Explain Panel**: Concept scores and highlighted sentences
- **Upload Modal**: Drag-and-drop document upload

## Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- OpenAI API key

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file:
```bash
cp .env.example .env
```

5. Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=sk-your-api-key-here
```

6. Run the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/health`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env` file:
```bash
VITE_API_URL=http://localhost:8000
```

4. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Docker Setup

Run both backend and frontend with Docker Compose:

```bash
docker-compose up --build
```

## API Endpoints

### Health
- `GET /health` - Health check

### Ingestion
- `POST /api/ingest` - Upload and ingest a PDF document
  - Form data: `file` (PDF), `collection_name` (optional)

### Query
- `POST /api/query` - Query the RAG system
  - Body: `{"query": "your question", "collection_name": "default", "top_k": 4}`

### Collections
- `GET /api/collections` - List all collections
- `DELETE /api/collections/{collection_name}` - Delete a collection

## Configuration

Environment variables (see `.env.example`):

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | - | OpenAI API key (required) |
| `LLM_MODEL` | `gpt-4o-mini` | OpenAI model for generation |
| `EMBED_MODEL` | `text-embedding-3-small` | OpenAI embedding model |
| `CHROMA_PERSIST_DIR` | `./chroma_data` | ChromaDB storage directory |
| `CHROMA_COLLECTION` | `default` | Default collection name |
| `UPLOAD_DIR` | `./uploads` | Temporary upload directory |
| `CORS_ORIGINS` | `http://localhost:5173` | Allowed CORS origins |
| `TOP_K` | `4` | Number of chunks to retrieve |
| `CHUNK_SIZE` | `500` | Chunk size in tokens |
| `CHUNK_OVERLAP` | `80` | Overlap between chunks in tokens |

## Project Structure

```
explainable-rag/
├── backend/
│   ├── app/
│   │   ├── api/              # API routes
│   │   ├── services/         # Business logic
│   │   ├── models/           # Pydantic schemas
│   │   ├── db/               # ChromaDB client
│   │   └── utils/            # Helper functions
│   ├── tests/                # Unit tests
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── hooks/            # Custom hooks
│   │   ├── api/              # API client
│   │   └── types/            # TypeScript types
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## Testing

Run backend tests:
```bash
cd backend
pytest
```

## License

MIT
