# app/services/chart_insights.py

from services.llm import llm


def generate_chart_insight(col_name: str, df) -> str:
    stats = df[col_name].describe().to_dict()

    prompt = f"""
    Você é um analista de dados.

    Analise a variável '{col_name}' com base nesses dados:

    {stats}

    Gere um insight curto e profissional.

    Máximo 3 linhas.
    """

    response = llm.invoke(prompt)

    if hasattr(response, "content"):
        return response.content
    return str(response)
