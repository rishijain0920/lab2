# Lab 2 / 4: Training Script for Wine Quality Prediction
# Student: Rishi Jain
# Roll No: 2022BCD0007

import json
import os
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import Lasso, LinearRegression, Ridge
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

ROLL_NO = "2022BCD0007"
STUDENT_NAME = "Rishi Jain"
MODEL_TYPE = os.getenv("MODEL_TYPE", "LinearRegression")
TEST_SIZE = float(os.getenv("TEST_SIZE", "0.2"))
RANDOM_STATE = int(os.getenv("RANDOM_STATE", "42"))
APPLY_SCALING = os.getenv("APPLY_SCALING", "true").lower() in {"1", "true", "yes", "y"}
ALPHA = float(os.getenv("ALPHA", "1.0"))


def build_model():
    model_name = MODEL_TYPE.strip().lower()
    if model_name == "linearregression":
        return LinearRegression(), None
    if model_name == "ridge":
        return Ridge(alpha=ALPHA), ALPHA
    if model_name == "lasso":
        return Lasso(alpha=ALPHA), ALPHA
    raise ValueError(f"Unsupported MODEL_TYPE: {MODEL_TYPE}")


def main():
    print("=" * 60)
    print(f"Student: {STUDENT_NAME}")
    print(f"Roll Number: {ROLL_NO}")
    print(f"Model Type: {MODEL_TYPE}")
    print(f"Test Size: {TEST_SIZE}")
    print(f"Scaling: {APPLY_SCALING}")
    print("=" * 60)

    artifacts_dir = Path("app/artifacts")
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv("data/winequality-red.csv", sep=";")
    print(f"Dataset shape: {df.shape}")

    X = df.drop("quality", axis=1)
    y = df["quality"]

    X_train_raw, X_test_raw, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )
    print(f"Training samples: {len(X_train_raw)}")
    print(f"Test samples: {len(X_test_raw)}")

    scaler = None
    if APPLY_SCALING:
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train_raw)
        X_test = scaler.transform(X_test_raw)
    else:
        X_train = X_train_raw
        X_test = X_test_raw

    model, alpha_used = build_model()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"\n{ROLL_NO} Training Results:")
    print(f"  MSE: {mse:.6f}")
    print(f"  R2 Score: {r2:.6f}")

    joblib.dump(model, artifacts_dir / "model.joblib")
    if scaler is not None:
        joblib.dump(scaler, artifacts_dir / "scaler.joblib")

    metrics = {
        "roll_no": ROLL_NO,
        "student_name": STUDENT_NAME,
        "model_type": MODEL_TYPE,
        "alpha": alpha_used,
        "test_size": TEST_SIZE,
        "random_state": RANDOM_STATE,
        "apply_scaling": APPLY_SCALING,
        "mse": round(mse, 6),
        "r2_score": round(r2, 6),
        "training_samples": len(X_train_raw),
        "test_samples": len(X_test_raw),
    }

    (artifacts_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    print("\nModel and metrics saved to app/artifacts/")
    print(f"{ROLL_NO} - Training completed successfully!")
    return metrics


if __name__ == "__main__":
    main()
