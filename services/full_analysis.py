# app/services/full_analysis.py

import logging
import os
from datetime import datetime

from services.data_processor import load_csv, basic_analysis, advanced_analysis
from services.charts import generate_chart, generate_correlation
from services.insights import generate_insights
from services.report_generator import generate_pdf
from services.chart_insights import generate_chart_insight

logger = logging.getLogger(__name__)


def run_full_analysis(file_path: str) -> str:
    df = load_csv(file_path)

    summary = basic_analysis(df)
    extra_insights = advanced_analysis(df)

    os.makedirs("charts", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    chart_data = []

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns[:3]
    for col in numeric_cols:
        chart_path = f"charts/{col}.png"
        generate_chart(df, col, chart_path)

        insight = generate_chart_insight(col, df)

        chart_data.append({
            "path": chart_path,
            "column": col,
            "insight": insight,
        })
        logger.info("Generated chart for column '%s'", col)

    # Correlation heatmap
    corr_path = "charts/correlation.png"
    generate_correlation(df, corr_path)

    insights = generate_insights(summary, extra_insights)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    pdf_path = f"outputs/report_{timestamp}.pdf"

    generate_pdf(pdf_path, insights, chart_data, summary)

    logger.info("PDF report generated: %s", pdf_path)
    return pdf_path
