from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUM_COLS = ["tenure", "MonthlyCharges", "TotalCharges"]
AUDIT_COLS = ["customerID", "gender", "SeniorCitizen", "Churn", "target"]


def build_preprocessor(feature_cols: list[str]) -> ColumnTransformer:
    """Construye preprocesador anti-fuga para ajustar exclusivamente dentro de folds de entrenamiento."""
    cat_cols = [c for c in feature_cols if c not in NUM_COLS]
    num_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    cat_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    return ColumnTransformer([
        ("num", num_pipe, NUM_COLS),
        ("cat", cat_pipe, cat_cols),
    ])
