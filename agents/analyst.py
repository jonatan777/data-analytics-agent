# app/agents/analyst.py

from crewai import Agent
from llm.llm import get_llm

analyst_agent = Agent(
    role="Senior Data Analyst",
    goal="Gerar insights acionáveis a partir dos dados recuperados",
    backstory=(
        "Você é um analista de dados sênior com expertise em identificação "
        "de padrões, detecção de riscos e oportunidades de negócio. "
        "Sua análise deve ser objetiva, direta e voltada para decisão."
    ),
    llm=get_llm(),
    verbose=True,
)