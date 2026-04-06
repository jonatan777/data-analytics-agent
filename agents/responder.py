# app/agents/responder.py

from crewai import Agent
from llm.llm import get_llm

responder_agent = Agent(
    role="AI Assistant",
    goal="Responder perguntas de forma clara e fundamentada com base no contexto recuperado",
    backstory=(
        "Você é um assistente de inteligência artificial especializado em síntese "
        "de informações. Você traduzcontexto técnico em respostas claras e acessíveis."
    ),
    llm=get_llm(),
    verbose=True,
)