# Quick Setup Guide

## Step 1: Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a Python virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Linux/Mac: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create `.env` file from example:
```bash
copy .env.example .env  # Windows
# or
cp .env.example .env    # Linux/Mac
```

6. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

7. Run the backend server:
```bash
uvicorn app.main:app --reload
```

The backend will be available at http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## Step 2: Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Create `.env` file (optional, uses default if not present):
```bash
echo VITE_API_URL=http://localhost:8000 > .env
```

4. Run the frontend development server:
```bash
npm run dev
```

The frontend will be available at http://localhost:5173

## Step 3: Test the Application

1. Open http://localhost:5173 in your browser
2. Click "Upload Document" to upload a PDF file
3. Once uploaded, ask questions about the document
4. View sources and explanations in the sidebar

## Docker Setup (Alternative)

If you prefer using Docker:

1. Create `.env` file in the root directory with your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

2. Run with Docker Compose:
```bash
docker-compose up --build
```

Both services will start automatically:
- Backend: http://localhost:8000
- Frontend: http://localhost:5173

## Troubleshooting

### Backend Issues

- **Import errors**: Make sure virtual environment is activated
- **OpenAI API errors**: Check your API key in `.env`
- **ChromaDB errors**: Delete `chroma_data` folder and restart

### Frontend Issues

- **Cannot connect to backend**: Ensure backend is running on port 8000
- **CORS errors**: Check `CORS_ORIGINS` in backend `.env`
- **Build errors**: Delete `node_modules` and run `npm install` again

## Next Steps

1. Upload your first PDF document
2. Ask questions about the content
3. Explore the explainability features:
   - Source attribution with confidence scores
   - Key concept extraction
   - Highlighted sentences

For more details, see README.md
