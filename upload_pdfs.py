import os
import time
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")
PDF_DIR = Path("pdfs")

if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY missing. Add it in your .env file.")
if not VECTOR_STORE_ID:
    raise RuntimeError("VECTOR_STORE_ID missing. Run create_vector_store.py first.")

client = OpenAI(api_key=API_KEY)


def upload_pdf(path: Path):
    print(f"Uploading: {path.name}")
    with path.open("rb") as f:
        uploaded = client.files.create(file=f, purpose="assistants")

    vector_file = client.vector_stores.files.create(
        vector_store_id=VECTOR_STORE_ID,
        file_id=uploaded.id,
    )
    return uploaded.id, vector_file.id


def main():
    PDF_DIR.mkdir(exist_ok=True)
    files = sorted(PDF_DIR.glob("*.pdf"))
    if not files:
        print("No PDF files found in the pdfs/ folder.")
        return

    print(f"Found {len(files)} PDF file(s).")
    for i, pdf in enumerate(files, start=1):
        try:
            file_id, vector_file_id = upload_pdf(pdf)
            print(f"[{i}/{len(files)}] Done | file_id={file_id} | vector_file_id={vector_file_id}")
            time.sleep(1)
        except Exception as e:
            print(f"[{i}/{len(files)}] Failed: {pdf.name}")
            print("Error:", e)


if __name__ == "__main__":
    main()
