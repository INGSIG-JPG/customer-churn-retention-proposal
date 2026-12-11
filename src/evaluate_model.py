import numpy as np
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def evaluate_model(pipe, X_test, y_test, threshold: float = 0.38, model_name: str = "Gradient Boosting") -> dict:
    """Evalua PR-AUC, Lift Top 20%, Brier score y metricas de clasificacion."""
    probs = pipe.predict_proba(X_test)[:, 1]
    preds = (probs >= threshold).astype(int)
    k20 = int(0.20 * len(y_test))
    top20_idx = np.argsort(probs)[::-1][:k20]
    lift20 = float(y_test.iloc[top20_idx].mean() / y_test.mean())

    return {
        "model_name": model_name,
        "pr_auc": float(average_precision_score(y_test, probs)),
        "roc_auc": float(roc_auc_score(y_test, probs)),
        "lift_top_20": lift20,
        "brier_score": float(brier_score_loss(y_test, probs)),
        "precision": float(precision_score(y_test, preds, zero_division=0)),
        "recall": float(recall_score(y_test, preds, zero_division=0)),
        "f1_score": float(f1_score(y_test, preds, zero_division=0)),
    }
