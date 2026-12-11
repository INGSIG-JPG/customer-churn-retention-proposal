import pandas as pd


def simulate_scenarios(df_customers: pd.DataFrame, churn_probs) -> pd.DataFrame:
    """Calcula beneficio esperado E_i = p_i * s * V_i - c - u * I_i bajo escenarios Conservador, Base y Optimista."""
    data = df_customers.copy()
    data["p_churn"] = churn_probs
    data["V_i"] = data["MonthlyCharges"] * 0.60 * 12.0
    data["I_i"] = data["MonthlyCharges"] * 0.15 * 3.0

    scenarios = [
        ("Conservador", 0.10, 15.0),
        ("Base", 0.20, 10.0),
        ("Optimista", 0.30, 5.0),
    ]
    rows = []
    for name, s_rate, c_cost in scenarios:
        exp_b = data["p_churn"] * s_rate * data["V_i"] - c_cost - 0.30 * data["I_i"]
        targeted = exp_b > 0
        rows.append({
            "Escenario": name,
            "Tasa_Exito_s": s_rate,
            "Costo_Contacto_c": c_cost,
            "Clientes_Objetivo": int(targeted.sum()),
            "Costo_Total_USD": round(float((c_cost + 0.30 * data.loc[targeted, "I_i"]).sum()), 2),
            "Beneficio_Neto_USD": round(float(exp_b[targeted].sum()), 2),
        })
    return pd.DataFrame(rows)
