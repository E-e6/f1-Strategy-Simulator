from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from src.ml_data import generate_dataset

def train_model():
    df = generate_dataset()

    X = df[["tyre_deg", "pit_loss", "safety_car_prob"]]
    y = df["best_strategy"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=6
    )
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))
    print(f"Model accuracy: {accuracy:.2f}")

    return model