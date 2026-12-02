import os
from dotenv import load_dotenv
from openrouter import OpenRouter

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY not found in .env")

with OpenRouter(api_key=api_key) as client:
    response = client.chat.send(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": "Explain RAG in simple terms using one practical example."
            }
        ],
        max_completion_tokens=300
    )

    print(response.choices[0].message.content)