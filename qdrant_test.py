
import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient

load_dotenv()

url = os.getenv("QDRANT_URL")
api_key = os.getenv("QDRANT_API_KEY")

if not url or not api_key:
    raise ValueError("QDRANT_URL or QDRANT_API_KEY is missing")

client = QdrantClient(
    url=url,
    api_key=api_key,
)

print("Connecting to Qdrant...")

if client.collection_exists("test_collection"):
    print("Connection successful!")
else:
    client.create_collection(
        collection_name="test_collection",
        vectors_config={
            "size": 4,
            "distance": "Cosine",
        },
    )
    print("Connection successful!")
    print("Test collection created!")

print("Collections:", client.get_collections())
