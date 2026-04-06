# app/agents/ingestor.py

from crewai import Agent


ingestor_agent = Agent(
    role="Data Ingestor",
    goal="Processar dados e salvar embeddings no banco vetorial",
    backstory="Especialista em ingestão de dados estruturados e não estruturados",
    llm="ollama/llama3.2:1b",
    verbose=True
)