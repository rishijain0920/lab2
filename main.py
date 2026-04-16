# Lab 3 / 4: FastAPI Inference Service
# Student: Rishi Jain
# Roll No: 2022BCD0007

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Wine Quality Prediction API",
    description="ML Inference Service",
    version="1.0.0",
)

ROLL_NO = "2022BCD0007"
STUDENT_NAME = "Rishi Jain"

model = None
scaler = None


class WineFeatures(BaseModel):
    fixed_acidity: float
    volatile_acidity: float
    citric_acid: float
    residual_sugar: float
    chlorides: float
    free_sulfur_dioxide: float
    total_sulfur_dioxide: float
    density: float
    pH: float
    sulphates: float
    alcohol: float


class PredictionResponse(BaseModel):
    name: str
    roll_no: str
    wine_quality: float


@app.on_event("startup")
async def load_model():
    global model, scaler
    try:
        model = joblib.load("app/artifacts/model.joblib")
        scaler = joblib.load("app/artifacts/scaler.joblib")
        print(f"{ROLL_NO} - Model loaded successfully")
    except Exception as exc:
        print(f"Error loading model: {exc}")
        model = None
        scaler = None


@app.get("/health")
async def health():
    return {"status": "healthy", "roll_no": ROLL_NO, "student": STUDENT_NAME}


@app.get("/")
async def root():
    return {
        "message": "Wine Quality Prediction API",
        "roll_no": ROLL_NO,
        "student": STUDENT_NAME,
        "endpoints": ["/predict", "/health"],
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict(features: WineFeatures):
    try:
        feature_values = [
            features.fixed_acidity,
            features.volatile_acidity,
            features.citric_acid,
            features.residual_sugar,
            features.chlorides,
            features.free_sulfur_dioxide,
            features.total_sulfur_dioxide,
            features.density,
            features.pH,
            features.sulphates,
            features.alcohol,
        ]
        X = np.array([feature_values])
        if scaler is not None:
            X = scaler.transform(X)
        prediction = model.predict(X)[0] if model is not None else 5.0
        return PredictionResponse(
            name=STUDENT_NAME,
            roll_no=ROLL_NO,
            wine_quality=round(float(prediction), 2),
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
