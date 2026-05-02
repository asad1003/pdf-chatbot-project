from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("OPENAI_API_KEY missing. Add it in your .env file first.")

store = client.vector_stores.create(name="PDF Chatbot Knowledge Base")
print("Your VECTOR_STORE_ID is:")
print(store.id)
print("\nCopy this ID into your .env file as VECTOR_STORE_ID=...")
