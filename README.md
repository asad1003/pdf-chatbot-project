# AI PDF Chatbot

A simple Python-based PDF chatbot project using FastAPI and OpenAI File Search. Upload PDFs, store them in a vector store, and ask questions based on the uploaded documents.

## Features

- Upload PDF files from a web interface
- Ask questions from uploaded PDFs
- Uses OpenAI File Search and Vector Stores
- FastAPI backend
- Clean HTML/CSS/JavaScript frontend
- CLI question-answer tool included
- Beginner-friendly setup

## Project Structure

```text
pdf-chatbot-project/
├── app.py
├── ask_cli.py
├── create_vector_store.py
├── upload_pdfs.py
├── requirements.txt
├── .env.example
├── .gitignore
├── pdfs/
│   └── .gitkeep
└── static/
    ├── index.html
    ├── style.css
    └── script.js
```

## Setup

### 1. Install Python packages

```bash
pip install -r requirements.txt
```

### 2. Create `.env`

Copy `.env.example` and rename it to `.env`.

```env
OPENAI_API_KEY=your_openai_api_key_here
VECTOR_STORE_ID=
OPENAI_MODEL=gpt-4.1-mini
APP_NAME=AI PDF Chatbot
```

### 3. Create Vector Store

```bash
python create_vector_store.py
```

Copy the printed vector store ID and paste it into your `.env` file:

```env
VECTOR_STORE_ID=vs_xxxxxxxxxxxxx
```

### 4. Upload PDFs

Option A: Put PDFs inside the `pdfs/` folder and run:

```bash
python upload_pdfs.py
```

Option B: Start the web app and upload PDFs from the browser.

### 5. Run the Web App

```bash
uvicorn app:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

### 6. CLI Test

```bash
python ask_cli.py
```

## Important Security Notes

Do not upload these to GitHub:

- `.env`
- API keys
- Private client PDFs
- Sensitive documents

Only upload `.env.example`.

## Service Use Case

This project can be used as a demo for:

- AI PDF chatbot
- AI document assistant
- Client knowledge base chatbot
- Company manual chatbot
- Policy or training document assistant
- RAG-based question-answering system
