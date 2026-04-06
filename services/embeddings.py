# app/services/embeddings.py

import os
from sentence_transformers import SentenceTransformer

from dotenv import load_dotenv
load_dotenv()

model_name = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
model = SentenceTransformer(model_name)


def generate_embedding(text: str) -> list[float]:
    return model.encode(text).tolist()
