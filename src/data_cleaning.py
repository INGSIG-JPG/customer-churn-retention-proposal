from __future__ import annotations
import pandas as pd


def load_and_clean_telco(filepath: str) -> tuple[pd.DataFrame, dict]:
    """Carga el dataset Telco Customer Churn y documenta limpieza sin eliminar filas innecesariamente."""
    df = pd.read_csv(filepath)
    initial_rows = len(df)
    duplicates = int(df.duplicated().sum())
    if duplicates > 0:
        df = df.drop_duplicates().reset_index(drop=True)

    # TotalCharges tiene valores vacios cuando tenure == 0 (sin facturacion acumulada)
    tc_numeric = pd.to_numeric(df["TotalCharges"], errors="coerce")
    missing_tc = int(tc_numeric.isna().sum())
    df["TotalCharges"] = tc_numeric.fillna(0.0)
    df["target"] = (df["Churn"] == "Yes").astype(int)

    report = {
        "initial_rows": initial_rows,
        "final_rows": len(df),
        "duplicates_removed": duplicates,
        "total_charges_imputed_zero": missing_tc,
    }
    return df, report
