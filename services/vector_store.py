# app/services/vector_store.py

import logging
from database.connection import engine
from services.embeddings import generate_embedding

logger = logging.getLogger(__name__)

def save_document(text: str):
    embedding = generate_embedding(text)

    query = """
    INSERT INTO embeddings (content, embedding)
    VALUES (%s, %s)
    """

    with engine.begin() as conn:
        conn.execute(query, (text, embedding))

    logger.info("Document saved to vector store (%d chars)", len(text))