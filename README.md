# Retención rentable en telecomunicaciones: a qué clientes contactar para reducir la cancelación

**Curso:** GCI World · Asignación final (reenvío de 24 horas)
**Autor/a:** [COMPLETAR: nombre] · **Fecha:** [COMPLETAR: fecha de entrega]
**Estado:** Fase 1 de 4 (definición del caso y documentación). El modelo todavía no se ha entrenado.

> **Entrega oficial:** se realiza en **Omnicampus**. Este repositorio es respaldo y evidencia; no la sustituye.

## 1. Resumen ejecutivo

Un operador de telefonía e internet residencial en California (compañía **ficticia** del dataset de ejemplo de IBM) pierde clientes y tiene que decidir a quién ofrecer una acción de retención con un presupuesto limitado. En la muestra, 1.869 de 7.043 clientes (26,5 %) figuran como cancelados, y sus cargos mensuales suman 139.131, el 30,5 % de la facturación mensual de la muestra (se asume USD).

El análisis descriptivo inicial muestra que la cancelación se concentra en contratos mensuales (42,7 %, frente a 11,3 % en anuales y 2,8 % en bienales; aportan el 88,6 % de las cancelaciones) y en el primer año de antigüedad (47,4 % entre 0 y 12 meses, frente a 9,5 % entre 49 y 72). Son asociaciones, no efectos causales.

Construiremos un clasificador que estime la probabilidad de cancelación de cada cliente y la cruzaremos con su valor para priorizar por beneficio esperado. **Modelo:** [PENDIENTE FASE 3] · **Métrica principal:** PR-AUC · **Puntuación:** [PENDIENTE FASE 3] · **Impacto esperado:** [PENDIENTE FASE 3]. La recomendación se validará con un piloto con grupo de control antes de escalar.

## 2. Problema empresarial

| Pregunta | Respuesta |
|---|---|
| Cliente | Dirección de Retención / CRM de un operador residencial (caso ficticio, datos de ejemplo) |
| Decisión | A qué clientes contactar, en qué orden y hasta dónde llega la campaña |
| Problema | Ofrecer incentivos a todos es caro; no actuar deja ir ingresos recurrentes |
| Importancia | Competencia de fibra e internet inalámbrico fijo en EE. UU. (ver sección 5) |
| Consecuencia de no actuar | Se pierde el ingreso recurrente de quienes cancelan y hay que reponerlo con captación |

**Pregunta de negocio:** ¿qué clientes tienen una combinación de riesgo y valor que hace rentable intervenir?

## 3. Objetivo medible

Estimar la probabilidad de cancelación de cada cliente, para que el equipo de Retención priorice a quién contactar y maximice el beneficio esperado neto del costo de la intervención.

Criterios de aceptación **fijados antes de entrenar** (son metas, no resultados), sobre un conjunto de prueba estratificado del 20 %:

| Criterio | Meta | Referencia sin modelo |
|---|---|---|
| PR-AUC | ≥ 0,55 | ≈ 0,265 (prevalencia) |
| *Lift* en el 20 % de mayor riesgo | ≥ 2,0 (equivale a capturar ≥ 40 % de las cancelaciones) | 1,0 |
| Brier score (calidad de las probabilidades) | menor que la referencia | ≈ 0,195 |

El éxito **de negocio** solo se mide en el piloto: diferencia de cancelación y de margen neto entre tratamiento y control.

## 4. Datos y limitaciones

| Campo | Valor |
|---|---|
| Dataset | Telco Customer Churn (IBM), archivo `Telco-Customer-Churn.csv` |
| Filas × columnas | 7.043 × 21 |
| Unidad | Un cliente por fila |
| Variable objetivo | `Churn` (Yes/No) |
| Variables principales | `tenure`, `Contract`, `MonthlyCharges`, `InternetService`, `PaymentMethod`, servicios adicionales |
| Periodo | El archivo no trae fechas. IBM describe la versión ampliada de estos datos como del tercer trimestre, sin año |
| Faltantes | 11 valores vacíos en `TotalCharges`, todos con `tenure = 0` (ninguno cancelado) |
| Duplicados | 0 filas o IDs duplicados; 22 filas repiten el perfil de otra al excluir el ID |
| Atípicos | Ninguno fuera de 1,5 × IQR en `tenure`, `MonthlyCharges` ni `TotalCharges` |

**Tratamiento previsto**

- `TotalCharges` vacío se fija en 0: son clientes sin facturación acumulada. Es una regla del dominio, no una estadística aprendida.
- Los perfiles repetidos se conservan porque tienen IDs distintos.
- No se eliminan filas.
- `customerID` no es predictor.
- `gender` y `SeniorCitizen` se excluyen del modelo y se usan solo para auditar errores por grupo.

**Limitaciones**

- Datos ficticios: no describen a un operador real ni al mercado de California.
- Una sola foto, sin fechas: no permite validación temporal ni medir estacionalidad, y no se puede comprobar que todas las variables se midieron antes de la cancelación.
- Sin satisfacción, quejas, calidad de red, precios de la competencia, margen ni motivo de cancelación.
- Sin historial de campañas: el modelo predice quién se va, **no** quién respondería a una oferta (Ascarza, 2018).
- La ventana de `Churn` no está definida en el archivo, así que la tasa no se anualiza ni se compara con tasas mensuales del sector.

Obtención y verificación del archivo: [`data/README.md`](data/README.md).

## 5. Análisis de mercado (resumen)

- Comcast perdió 144.000 clientes residenciales de banda ancha en el 3T 2026; la nota que lo reporta lo atribuye a la competencia de fibra e inalámbrico fijo (Broadband Breakfast, 2026).
- Charter perdió 233.000 clientes de internet en el 3T 2026 frente a 171.000 en el 3T 2025, cifras pro forma con Cox (Charter, 2026).
- La satisfacción con proveedores de internet fue 73/100: 76 en fibra y 71 en no fibra (ACSI, 2026).
- En California, una oferta de retención durante la cancelación está permitida si el cliente puede seguir cancelando de inmediato, con condiciones específicas por teléfono y en línea (AB 2863).

**Implicación:** retener es una prioridad competitiva, y la oferta debe ser selectiva, medible y sin trabas a la cancelación. Detalle en [`docs/market_analysis.md`](docs/market_analysis.md).

## 6. EDA y modelado

| Paso | Decisión de diseño |
|---|---|
| Tipo de problema | Clasificación binaria con desbalance moderado (26,5 % positivos) |
| Modelos | Línea base (`DummyClassifier`), regresión logística, Random Forest, Gradient Boosting |
| División | 80/20 estratificada, `random_state=42` |
| Selección | Validación cruzada estratificada de 5 particiones, solo en entrenamiento |
| Anti-fuga | Imputación, escalado y codificación dentro de un `Pipeline`, ajustados en cada *fold* |
| Umbral | Se elige con predicciones *out-of-fold* de entrenamiento, nunca con la prueba |
| Métrica principal | PR-AUC, informativa con clases desbalanceadas (Saito & Rehmsmeier, 2015) |
| Métricas secundarias | ROC-AUC, precision, recall, F1, Brier, *lift*, matriz de confusión, beneficio esperado |

Hipótesis para el EDA: los clientes de fibra cancelan más que los de DSL (41,9 % frente a 19,0 %) y pagan más (cargo medio 91,50 frente a 58,10). Hay que comprobar cuánto de esa diferencia se explica por precio, contrato y antigüedad.

**Resultados del modelo:** [PENDIENTE FASE 3]

## 7. Propuesta empresarial e impacto (diseño)

La propuesta final saldrá de los resultados del modelo. La lógica de decisión es:

**Matriz valor-riesgo**

| | Valor bajo | Valor alto |
|---|---|---|
| **Riesgo alto** | Acción automatizada de bajo costo | **Prioridad 1:** contacto personalizado |
| **Riesgo bajo** | No intervenir | Cuidado de la relación, sin descuento |

**Beneficio esperado por cliente**

```
B_i = p_i × s × V_i − C − a × D_i        con V_i = m × MonthlyCharges_i × H
```

Se interviene si `B_i > 0`, es decir, si `p_i > (C + a × D_i) / (s × V_i)`.

**Supuestos provisionales** (no provienen del dataset ni de fuentes; hay que validarlos):

| Símbolo | Supuesto | Conservador | Base | Optimista |
|---|---|---|---|---|
| `s` | Fracción de cancelaciones evitadas | 10 % | 20 % | 30 % |
| `C` | Costo de contacto por cliente (USD) | 15 | 10 | 5 |
| `m` | Margen de contribución | 50 % | 50 % | 50 % |
| `H` | Meses de valor conservado | 12 | 12 | 12 |
| `a` | Proporción de contactados que usa el incentivo | 30 % | 30 % | 30 % |
| `D_i` | Incentivo: 10 % del cargo mensual durante 3 meses | igual | igual | igual |

Ejemplo con un cargo de USD 75: el umbral de rentabilidad es p ≈ 0,19 en el escenario base y p ≈ 0,48 en el conservador. La decisión depende mucho de `s`, que solo el piloto puede medir.

**Riesgos de sobreestimar:** pagar incentivos a quien se habría quedado, clientes que reaccionan mal al contacto, costos indirectos, errores del modelo, estacionalidad, canibalización (migrar a planes más baratos) y datos no representativos.

**Piloto A/B:** asignación aleatoria a tratamiento o control, estratificada por nivel de riesgo y valor. Incluye clientes de riesgo medio para medir quién responde. Métrica principal: diferencia de cancelación. Guardrails: margen neto, quejas, bajas de plan y cumplimiento de AB 2863. El tamaño de muestra y las reglas de escalamiento se calculan en la Fase 3.

## 8. Reproducción

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt                     # o: conda env create -f environment.yml
mkdir -p data/raw
curl -L -o data/raw/Telco-Customer-Churn.csv https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
jupyter lab                                          # notebooks 01 a 06 en orden (Fase 3)
```

## 9. Estructura

| Ruta | Contenido | Estado |
|---|---|---|
| `README.md`, `data/`, `references/`, `docs/` | Documentación y mercado | Fase 1 |
| `requirements.txt`, `environment.yml`, `.gitignore` | Entorno | Fase 1 |
| `src/` | Código modular | Fase 2 |
| `notebooks/`, `figures/` | Análisis y gráficos | Fase 3 |
| `slides/` | Presentación y checklist | Fase 4 |

## 10. Nota sobre la rúbrica

Los materiales consultados describen criterios cualitativos, sin puntos ni porcentajes. Revisa en Omnicampus si la actividad oficial publica una rúbrica numérica, el idioma exigido y la hora límite. Si reenvías, adjunta de nuevo **todos** los archivos.

Referencias completas y uso de IA: [`references/references.md`](references/references.md).
