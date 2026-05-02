import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY missing. Add it in your .env file.")
if not VECTOR_STORE_ID:
    raise RuntimeError("VECTOR_STORE_ID missing. Run create_vector_store.py first.")

client = OpenAI(api_key=API_KEY)

SYSTEM_INSTRUCTIONS = """
You are a helpful PDF chatbot.
Answer using only the uploaded PDF knowledge base.
If the answer is not found in the PDFs, say clearly: "I could not find this information in the uploaded PDFs."
Keep answers clear, practical, and concise.
"""


def ask(question: str) -> str:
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
    return response.output_text


print("AI PDF Chatbot CLI")
print("Type 'exit' to quit.\n")
while True:
    q = input("Ask: ").strip()
    if q.lower() in {"exit", "quit", "q"}:
        break
    if not q:
        continue
    print("\nAnswer:\n" + ask(q) + "\n")
