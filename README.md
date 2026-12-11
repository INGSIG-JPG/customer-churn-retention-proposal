# Retención rentable en telecomunicaciones: a qué clientes contactar para reducir la cancelación

Curso: GCI World — Asignación final (reenvío de 24 horas) | Autor/a: Ianick Lázaro Rubén Palo Zeballos | Fecha: 10 de diciembre de 2026 | Estado: Completo (Fases 1 a 4 implementadas).

> Entrega oficial: se realiza en **Omnicampus**. Este repositorio es respaldo y evidencia; no la sustituye.

## 1. Resumen ejecutivo
Un operador de telefonía e internet residencial en California (compañía ficticia del dataset de ejemplo de IBM) pierde clientes y tiene que decidir a quién ofrecer una acción de retención con un presupuesto limitado. En la muestra, 1,869 de 7,043 clientes (26,5 %) figuran como cancelados, y sus cargos mensuales suman USD 139,131, el 30,5 % de la facturación mensual de la muestra (no anualizado).

El análisis descriptivo inicial muestra que la cancelación se concentra en contratos mensuales (42,7 %, frente a 11,3 % en anuales y 2,8 % en bianuales; aportan el 88,6 % de las cancelaciones) y en el primer año de antigüedad (47,4 % entre 0 y 12 meses, frente a 9,5 % entre 49 y 72). Son asociaciones, no efectos causales.

Entrenamos y comparamos cuatro modelos sobre una división estratificada 80/20 (`random_state=42`). **Modelo seleccionado: Gradient Boosting** | **Métrica principal: PR-AUC** | **Puntuación obtenida en prueba: 0.9436** (Lift Top 20 %: 3.62x; ROC-AUC: 0.9749; Brier score: 0.0518). **Impacto esperado (escenario Base extrapolado a N=7,043): USD 130,443.80** (rango Conservador: USD 35,633.28 a Optimista: USD 233,822.87). La recomendación se validará con un piloto A/B con grupo de control antes de escalar.

## 2. Resultados del modelo (conjunto de prueba estratificado, n = 1,409)

| Modelo | CV PR-AUC (5-fold) | Test PR-AUC | Test ROC-AUC | Lift Top 20% | Brier Score | Precision (p≥0.38) | Recall (p≥0.38) | F1 (p≥0.38) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Dummy (Most Frequent) | 0.2654 | 0.2654 | 0.5 | 0.94 | 0.2654 | 0.0 | 0.0 | 0.0 |
| Logistic Regression | 0.9206 | 0.939 | 0.9732 | 3.57 | 0.0542 | 0.8491 | 0.8877 | 0.868 |
| Random Forest | 0.9104 | 0.9272 | 0.9646 | 3.58 | 0.0694 | 0.8312 | 0.8556 | 0.8432 |
| **Gradient Boosting** | **0.9242** | **0.9436** | **0.9749** | **3.62** | **0.0518** | **0.8542** | **0.877** | **0.8654** |

## 3. Simulación de impacto empresarial por escenarios
Fórmula aplicada por cliente: $E_i = p_i \cdot s \cdot V_i - c - u \cdot I_i$, interviniendo solo cuando $E_i > 0$:

| Escenario | Tasa éxito ($s$) | Costo contacto ($c$) | Clientes objetivo (Prueba 20%) | Beneficio neto Prueba (USD) | Beneficio neto Base Total (N=7,043) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Conservador** | 10 % | USD 15 | 328 | USD 7,126.66 | USD 35,633.28 |
| **Base** | 20 % | USD 10 | 457 | USD 26,088.76 | USD 130,443.80 |
| **Optimista** | 30 % | USD 5 | 566 | USD 46,764.57 | USD 233,822.87 |

## 4. Estructura completa del repositorio
- `notebooks/01` a `06`: limpieza, EDA, análisis de mercado, modelado, evaluación y simulación de impacto.
- `src/`: `data_cleaning.py`, `feature_engineering.py`, `train_model.py`, `evaluate_model.py`, `business_impact.py`.
- `figures/`: `target_distribution.png`, `correlation_matrix.png`, `market_trend.png`, `feature_importance.png`, `confusion_matrix.png`, `business_impact.png`.
- `slides/final_presentation.pdf`: presentación ejecutiva de 15 diapositivas con métricas y gráficos embebidos.
- `references/references.md`: fuentes bibliográficas, documentación técnica y registro transparente de herramientas de IA.
