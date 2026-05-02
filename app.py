import os
import tempfile
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
APP_NAME = os.getenv("APP_NAME", "AI PDF Chatbot")

if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY missing. Add it in your .env file.")
if not VECTOR_STORE_ID:
    raise RuntimeError("VECTOR_STORE_ID missing. Run create_vector_store.py first.")

client = OpenAI(api_key=API_KEY)
app = FastAPI(title=APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

SYSTEM_INSTRUCTIONS = """
You are a helpful PDF chatbot for a client knowledge base.
Rules:
1. Answer only from the uploaded PDF documents.
2. If the answer is not found, say: "I could not find this information in the uploaded PDFs."
3. Do not guess, invent, or use outside knowledge.
4. Keep the answer clear, professional, and easy to understand.
5. If the user asks for a summary, organize it with short headings or bullets.
"""


class AskRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:
            temp.write(await file.read())
            temp_path = temp.name

        with open(temp_path, "rb") as f:
            uploaded = client.files.create(file=f, purpose="assistants")

        vector_file = client.vector_stores.files.create(
            vector_store_id=VECTOR_STORE_ID,
            file_id=uploaded.id,
        )

        os.remove(temp_path)

        return {
            "message": "PDF uploaded successfully.",
            "filename": file.filename,
            "file_id": uploaded.id,
            "vector_file_id": vector_file.id,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask")
def ask_question(payload: AskRequest):
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question is required.")

    try:
        response = client.responses.create(
            model=MODEL,
            input=question,
            instructions=SYSTEM_INSTRUCTIONS,
            tools=[
                {
                    "type": "file_search",
                    "vector_store_ids": [VECTOR_STORE_ID],
                }
            ],
        )

        return {
            "question": question,
            "answer": response.output_text,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
