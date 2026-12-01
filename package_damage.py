import argparse

import numpy as np
from sklearn.tree import DecisionTreeClassifier

TRAINING_FEATURES = np.array([
    [1, 30, 5], [2, 40, 8], [3, 45, 10], [4, 50, 12],
    [7, 70, 20], [8, 80, 25], [9, 90, 30], [6, 65, 18],
    [2, 35, 15], [5, 55, 8], [10, 85, 35], [1, 20, 2],
], dtype=float)
TRAINING_LABELS = np.array([
    "intact", "intact", "intact", "intact", "damaged", "damaged",
    "damaged", "damaged", "intact", "damaged", "damaged", "intact",
])


def build_model() -> DecisionTreeClassifier:
    model = DecisionTreeClassifier(max_depth=4, random_state=42)
    model.fit(TRAINING_FEATURES, TRAINING_LABELS)
    return model


def predict_condition(impact: float, humidity: float, age: float) -> str:
    if impact < 0 or not 0 <= humidity <= 100 or age < 0:
        raise ValueError("Impact and age cannot be negative; humidity must be 0-100")
    return str(build_model().predict([[impact, humidity, age]])[0])


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify package condition.")
    parser.add_argument("--impact", type=float, required=True)
    parser.add_argument("--humidity", type=float, required=True)
    parser.add_argument("--age", type=float, required=True)
    args = parser.parse_args()
    print(f"Predicted condition: {predict_condition(args.impact, args.humidity, args.age)}")


if __name__ == "__main__":
    main()
