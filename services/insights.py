# app/services/insights.py

import logging
from services.llm import llm

logger = logging.getLogger(__name__)


def generate_insights(summary: dict, extra_insights: list) -> str:
    prompt = f"""
    Você é um analista de dados sênior.

    Gere insights claros, organizados e profissionais.

     Foque em:
    - padrões importantes
    - riscos
    - oportunidades
    - recomendações de negócio

    IMPORTANTE:
    - Use frases curtas
    - Separe cada insight em uma nova linha
    - Seja direto e objetivo
    - Linguagem de negócio

    Dados:
    {summary}

    Observações:
    {extra_insights}
    """

    response = llm.invoke(prompt)

    if hasattr(response, "content"):
        return response.content
    return str(response)
