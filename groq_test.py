
import os
from dotenv import load_dotenv
from groq import Groq

# Load API keys from .env
load_dotenv()

# Check API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env")

# Initialize Groq
client = Groq(api_key=api_key)

# Send your first prompt
response = client.chat.completions.create(
   model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI engineering tutor."
        },
        {
            "role": "user",
            "content": "Explain what a Large Language Model is in simple terms."
        }
    ],
)

# Display response
print("\n===== GROQ RESPONSE =====\n")
print(response.choices[0].message.content)
print("\n===== SUCCESS =====")
