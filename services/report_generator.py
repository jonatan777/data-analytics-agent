# app/services/report_generator.py

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak,
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors


def generate_pdf(output_path: str, insights: str, chart_data: list, summary: dict):
    doc = SimpleDocTemplate(output_path, pagesize=A4)

    title_style = ParagraphStyle(
        name="title",
        fontSize=22,
        leading=26,
        spaceAfter=20,
    )

    section_style = ParagraphStyle(
        name="section",
        fontSize=16,
        leading=20,
        textColor=colors.darkblue,
        spaceAfter=10,
    )

    card_title = ParagraphStyle(
        name="card_title",
        fontSize=13,
        leading=16,
        textColor=colors.black,
        spaceAfter=6,
    )

    body_style = ParagraphStyle(
        name="body",
        fontSize=10,
        leading=14,
        spaceAfter=10,
    )

    elements = []

    elements.append(Paragraph("Data Analytics Report", title_style))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph("Resumo Geral", section_style))
    resumo = (
        f"Linhas: {summary['shape'][0]}<br/>"
        f"Colunas: {summary['shape'][1]}<br/>"
        f"Campos principais: {', '.join(str(c) for c in summary['columns'][:5])}"
    )
    elements.append(Paragraph(resumo, body_style))
    elements.append(Spacer(1, 15))

    elements.append(Paragraph("Insights Gerais", section_style))
    elements.append(Paragraph(insights.replace("\n", "<br/>"), body_style))

    elements.append(PageBreak())

    elements.append(Paragraph("Análise Visual Inteligente", section_style))

    for item in chart_data:
        elements.append(
            Paragraph(f"Variável: {item['column']}", card_title)
        )
        elements.append(Image(item["path"], width=450, height=260))
        elements.append(Paragraph(
            f"<b>Insight:</b> {item['insight']}",
            body_style,
        ))
        elements.append(Spacer(1, 20))

    doc.build(elements)
