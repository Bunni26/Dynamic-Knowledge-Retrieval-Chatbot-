# Groq Setup Guide

## Get Your Groq API Key

1. Go to: https://console.groq.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `gsk_`)

## Update .env File

Edit `backend/.env`:

```bash
GROQ_API_KEY=gsk_your_actual_api_key_here
LLM_MODEL=llama3-8b-8192
EMBED_MODEL=all-MiniLM-L6-v2
```

## Install Dependencies

```bash
cd backend
pip install groq
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

## Start the Server

```bash
python run_server.py
```

## Benefits of Groq

- ✅ **Fast inference** - Much faster than local models
- ✅ **No local resources** - Runs in the cloud
- ✅ **Free tier available** - Generous free quota
- ✅ **Multiple models** - llama3-8b-8192, mixtral, etc.
- ✅ **No installation** - Just need API key

## Available Models

You can change `LLM_MODEL` in `.env` to:

- `llama3-8b-8192` (default, recommended)
- `llama3-70b-8192` (more capable, slower)
- `mixtral-8x7b-32768` (good balance)
- `gemma-7b-it` (lightweight)

## Troubleshooting

### API Key Error
- Make sure you copied the full key from Groq console
- Check that `.env` file is in the backend directory
- Restart the server after updating `.env`

### Rate Limits
- Free tier has rate limits
- Upgrade to paid plan if needed
- Check usage at: https://console.groq.com/

## Test It

Once configured, upload a PDF and ask questions. Answers will come from Groq's fast LLM API!
