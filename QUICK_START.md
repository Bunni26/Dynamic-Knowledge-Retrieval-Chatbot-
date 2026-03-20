# Quick Start Guide - Explainable RAG

Get your RAG system running in 5 minutes!

## Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key

## 🚀 Fast Setup (Windows)

### 1. Get Your OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy it (starts with `sk-`)

### 2. Setup Backend

```bash
cd explainable-rag\backend

# Create .env file
copy .env.example .env

# Edit .env and add your API key:
# OPENAI_API_KEY=sk-your-actual-key-here

# Run the startup script (installs dependencies automatically)
run_server.bat
```

The backend will start at http://localhost:8000

### 3. Setup Frontend (New Terminal)

```bash
cd explainable-rag\frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

The frontend will start at http://localhost:5173

### 4. Test It!

1. Open http://localhost:5173 in your browser
2. Click "Upload Document"
3. Upload a PDF file
4. Ask questions about it!

## 🐧 Fast Setup (Linux/Mac)

### 1. Get Your OpenAI API Key
Same as above

### 2. Setup Backend

```bash
cd explainable-rag/backend

# Create .env file
cp .env.example .env

# Edit .env and add your API key
nano .env  # or use your favorite editor

# Run the startup script
chmod +x run_server.sh
./run_server.sh
```

### 3. Setup Frontend (New Terminal)

```bash
cd explainable-rag/frontend
npm install
npm run dev
```

### 4. Test It!
Same as above

## 🐳 Docker Setup (All Platforms)

```bash
cd explainable-rag

# Create .env with your API key
echo "OPENAI_API_KEY=sk-your-key-here" > .env

# Start everything
docker-compose up --build
```

- Backend: http://localhost:8000
- Frontend: http://localhost:5173

## 📝 Manual Setup

### Backend

```bash
cd explainable-rag/backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env
cp .env.example .env
# Add your OPENAI_API_KEY to .env

# Run server
uvicorn app.main:app --reload
```

### Frontend

```bash
cd explainable-rag/frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

## 🧪 Test the API

```bash
cd explainable-rag/backend

# Run test script
python test_api.py
```

## 📚 Example Usage

### Using the Web Interface

1. **Upload a Document**
   - Click "Upload Document"
   - Drag & drop or select a PDF
   - Choose a collection name (optional)
   - Click "Upload"

2. **Ask Questions**
   - Type your question in the input box
   - Press Enter or click "Send"
   - View the answer with sources

3. **Explore Explanations**
   - Check the sidebar for:
     - Retrieved source chunks
     - Confidence scores
     - Key concepts
     - Highlighted sentences

### Using the API

```python
import requests

# Upload document
with open('document.pdf', 'rb') as f:
    files = {'file': ('document.pdf', f, 'application/pdf')}
    response = requests.post('http://localhost:8000/api/ingest', files=files)
    print(response.json())

# Query
query = {
    "query": "What is the main topic?",
    "collection_name": "default",
    "top_k": 4
}
response = requests.post('http://localhost:8000/api/query', json=query)
result = response.json()

print(f"Answer: {result['answer']}")
print(f"Sources: {len(result['sources'])}")
```

## 🔍 Verify Installation

### Check Backend
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "chroma_connected": true
}
```

### Check Frontend
Open http://localhost:5173 in your browser

### Check API Docs
Open http://localhost:8000/docs for interactive API documentation

## ❓ Troubleshooting

### Backend won't start
- **Check Python version:** `python --version` (need 3.11+)
- **Check .env file:** Make sure OPENAI_API_KEY is set
- **Check port:** Make sure 8000 is not in use

### Frontend won't start
- **Check Node version:** `node --version` (need 18+)
- **Clear cache:** Delete `node_modules` and run `npm install` again
- **Check port:** Make sure 5173 is not in use

### CORS errors
- Make sure backend is running on port 8000
- Check CORS_ORIGINS in backend .env

### OpenAI API errors
- Verify your API key is correct
- Check you have credits in your OpenAI account
- Verify internet connection

### ChromaDB errors
- Delete `backend/chroma_data` folder
- Restart the backend server

## 📖 Documentation

- **Full Documentation:** See `README.md`
- **API Reference:** See `API_REFERENCE.md`
- **Implementation Details:** See `IMPLEMENTATION_STATUS.md`
- **Setup Guide:** See `SETUP.md`

## 🎯 Key Features

✅ PDF document ingestion  
✅ Semantic search with ChromaDB  
✅ Context-aware answers (no hallucination)  
✅ Source attribution with scores  
✅ Concept extraction  
✅ Explainability features  
✅ Multiple collections  
✅ Beautiful UI  

## 💡 Tips

1. **Start with small PDFs** (< 50 pages) for testing
2. **Ask specific questions** for better results
3. **Use different collections** to organize documents
4. **Check the sources** to verify answers
5. **Review concept scores** to understand relevance

## 🆘 Need Help?

1. Check the documentation files
2. Run the test script: `python backend/test_api.py`
3. Check API docs: http://localhost:8000/docs
4. Review the logs in the terminal

## 🎉 You're Ready!

Your explainable RAG system is now running. Upload a document and start asking questions!
