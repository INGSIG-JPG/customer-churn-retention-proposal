# Business Proposal for Reducing Customer Churn Using Machine Learning

## Executive Summary
This project addresses customer churn by combining market context, exploratory data analysis (EDA), and machine learning to identify high-risk customers and prioritize targeted retention actions. All metrics, financial values, and assumptions must come from verified dataset execution, cited external sources, or explicitly marked assumptions (`[SUPUESTO DECLARADO]`), without inventing results.

## Business Problem & Measurable Objective
- **Client & decision:** `[COMPLETAR: Cliente/industria y decisión de retención a tomar]`.
- **Objective:** Predict customer churn risk (`[COMPLETAR: variable objetivo]`) and prioritize high-value, high-risk customers using an evaluated model metric (`[COMPLETAR: Modelo, Métrica y Puntuación]`) and a controlled pilot test before scaling.

## Dataset & Limitations
- Place authorized raw data inside `data/raw/` (excluded by `.gitignore`; never commit personal data, passwords, tokens, API keys, or restricted datasets).
- Document dataset name, source, row/column counts, time period, target variable, key features, cleaning steps (including exact rows removed and why), and limitations (`[COMPLETAR CON DATASET REAL]`).

## Repository Structure & How to Reproduce
- `notebooks/01` to `06`: data loading/cleaning, EDA, market analysis, modeling, evaluation, and business impact simulation (using relative paths and `random_state=42`).
- `src/`: `data_cleaning.py`, `feature_engineering.py`, `train_model.py`, `evaluate_model.py`, and `business_impact.py`.
- `figures/`: charts with titles, axis labels, units, legends/sources when applicable, and written interpretations.
- `slides/build_presentation.py` & `slides/final_presentation.pdf`: 15-slide executive deck script and PDF export.
- `references/references.md`: full citations (keeping direct quotes below 40% of the work and logging AI usage transparently).

## Submission Note
GitHub serves as a backup and organization record; official submission is made in Omnicampus. For any resubmission within the 24-hour window, attach all required files together, verify the latest version, and check Omnicampus for any official numerical grading rubric.
