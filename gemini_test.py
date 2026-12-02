
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
   model="gemini-3.5-flash-lite",
    contents="Explain what an AI agent is in simple terms."
)

print("\n===== GEMINI RESPONSE =====\n")
print(response.text)
print("\n===== SUCCESS =====")
