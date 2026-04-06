# app/services/charts.py

import matplotlib
matplotlib.use("Agg")  # non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns


def generate_chart(df, column: str, output_path: str):
    plt.figure(figsize=(8, 4.5))

    sns.histplot(data=df, x=column, bins=30, kde=True, color="#2563eb")

    plt.title(f"Distribuição de {column}", fontsize=12, fontweight="bold")
    plt.xlabel(column)
    plt.ylabel("Frequência")
    plt.tight_layout()
    plt.grid(alpha=0.3)

    plt.savefig(output_path, dpi=150)
    plt.close()


def generate_correlation(df, output_path: str):
    corr = df.corr(numeric_only=True)

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.8},
    )
    plt.title("Correlação entre variáveis", fontsize=12, fontweight="bold")
    plt.tight_layout()

    plt.savefig(output_path, dpi=150)
    plt.close()
