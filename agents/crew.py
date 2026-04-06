# app/agents/crew.py

import logging
from crewai import Crew, Task
from agents.rag_agent import rag_agent
from agents.responder import responder_agent
from agents.analyst import analyst_agent
from services.rag_pipeline import retrieve_context
from llm.llm import get_llm

logger = logging.getLogger(__name__)


def run_crew(question: str) -> str:
    context = retrieve_context(question)

    if not context:
        logger.warning("No documents found for query: %s", question)
        return "Não encontrei documentos relevantes para responder essa pergunta."

    context_str = "\n".join(str(doc) for doc in context)

    rag_task = Task(
        description=f"Buscar contexto relevante para a pergunta: {question}",
        expected_output="Lista de documentos relevantes",
        agent=rag_agent,
    )

    response_task = Task(
        description=(
            f"Responder à pergunta: {question}\n"
            f"Use o seguinte contexto:\n{context_str}"
        ),
        expected_output="Resposta clara e fundamentada",
        agent=responder_agent,
    )

    analysis_task = Task(
        description=(
            f"Gerar insights analíticos baseados no contexto:\n{context_str}"
        ),
        expected_output="Lista de insights objetivos",
        agent=analyst_agent,
    )

    crew = Crew(
        agents=[rag_agent, responder_agent, analyst_agent],
        tasks=[rag_task, response_task, analysis_task],
        llm=get_llm(),
        verbose=True,
    )

    result = crew.kickoff()
    logger.info("Crew completed for question: %s", question)
    return str(result)