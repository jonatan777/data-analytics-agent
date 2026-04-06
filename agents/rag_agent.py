# app/agents/rag_agent.py

from crewai import Agent
from llm.llm import get_llm

rag_agent = Agent(
    role="RAG Retriever",
    goal="Recuperar os documentos mais relevantes do banco vetorial para a consulta",
    backstory=(
        "Você é especialista em busca semântica e recuperação de informações "
        "em bases de dados vetoriais. Sua missão é encontrar os trechos mais "
        "relevantes para embasar análises downstream."
    ),
    llm=get_llm(),
    verbose=True,
)