from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


def get_candidate_pipelines(preprocessor, random_state: int = 42) -> dict[str, Pipeline]:
    """Devuelve diccionario de pipelines comparables con semilla fija."""
    return {
        "Dummy (Most Frequent)": Pipeline([
            ("prep", preprocessor),
            ("model", DummyClassifier(strategy="most_frequent")),
        ]),
        "Logistic Regression": Pipeline([
            ("prep", preprocessor),
            ("model", LogisticRegression(max_iter=1000, random_state=random_state)),
        ]),
        "Random Forest": Pipeline([
            ("prep", preprocessor),
            ("model", RandomForestClassifier(n_estimators=200, max_depth=8, random_state=random_state)),
        ]),
        "Gradient Boosting": Pipeline([
            ("prep", preprocessor),
            ("model", GradientBoostingClassifier(n_estimators=150, learning_rate=0.08, max_depth=3, random_state=random_state)),
        ]),
    }
