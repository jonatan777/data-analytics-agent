# app/services/rag_pipeline.py

import logging
from services.embeddings import generate_embedding
from database.connection import engine

logger = logging.getLogger(__name__)


def retrieve_context(question: str, top_k: int = 5) -> list[str]:
    embedding = generate_embedding(question)

    query = """
    SELECT content
    FROM embeddings
    ORDER BY embedding <-> %s::vector
    LIMIT %s
    """

    with engine.connect() as conn:
        result = conn.execute(query, (embedding, top_k))
        rows = [row[0] for row in result.fetchall()]

    logger.info("Retrieved %d documents for query", len(rows))
    return rows
