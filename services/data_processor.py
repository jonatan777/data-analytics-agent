# app/services/data_processor.py

import pandas as pd


def load_csv(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df


def basic_analysis(df: pd.DataFrame) -> dict:
    return {
        "columns": list(df.columns),
        "shape": df.shape,
        "describe": df.describe().to_dict(),
    }


def advanced_analysis(df: pd.DataFrame) -> list[str]:
    insights = []

    # Missing values
    nulls = df.isnull().sum()
    for col, val in nulls.items():
        if val > 0:
            insights.append(
                f"A coluna '{col}' possui {val} valores nulos "
                f"({val / len(df) * 100:.1f}%)"
            )

    # Correlation
    corr = df.corr(numeric_only=True)
    for col in corr.columns:
        for idx in corr.index:
            if col != idx and abs(corr.loc[col, idx]) > 0.7:
                insights.append(
                    f"Alta correlação entre '{col}' e '{idx}' "
                    f"(r={corr.loc[col, idx]:.2f})"
                )

    # Outliers
    for col in df.select_dtypes(include=["int64", "float64"]):
        mean = df[col].mean()
        std = df[col].std()
        if std == 0:
            continue
        outliers = df[
            (df[col] > mean + 3 * std) | (df[col] < mean - 3 * std)
        ]
        if len(outliers) > 0:
            insights.append(
                f"Possíveis outliers detectados em '{col}' "
                f"({len(outliers)} valores)"
            )

    return insights
