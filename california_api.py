# Lab 8: FastAPI Inference Service for California Housing
# Student: Rishi Jain
# Roll No: 2022BCD0007

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="California Housing Prediction API",
    description="ML Inference Service - California Housing",
    version="1.0.0",
)

ROLL_NO = "2022BCD0007"
STUDENT_NAME = "Rishi Jain"

model = None
scaler = None


class HousingFeatures(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float


class PredictionResponse(BaseModel):
    name: str
    roll_no: str
    median_house_value: float


@app.on_event("startup")
async def load_model():
    global model, scaler
    try:
        model = joblib.load("app/artifacts/california_model.joblib")
        scaler = joblib.load("app/artifacts/california_scaler.joblib")
        print(f"{ROLL_NO} - California model loaded successfully")
    except Exception as exc:
        print(f"Error loading California model: {exc}")
        model = None
        scaler = None


@app.get("/health")
async def health():
    return {"status": "healthy", "roll_no": ROLL_NO, "student": STUDENT_NAME}


@app.get("/")
async def root():
    return {
        "message": "California Housing Prediction API",
        "roll_no": ROLL_NO,
        "student": STUDENT_NAME,
        "endpoints": ["/predict", "/health"],
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict(features: HousingFeatures):
    try:
        feature_values = [[
            features.MedInc,
            features.HouseAge,
            features.AveRooms,
            features.AveBedrms,
            features.Population,
            features.AveOccup,
            features.Latitude,
            features.Longitude,
        ]]
        X = np.array(feature_values)
        if scaler is not None:
            X = scaler.transform(X)
        prediction = model.predict(X)[0] if model is not None else 0.0
        return PredictionResponse(
            name=STUDENT_NAME,
            roll_no=ROLL_NO,
            median_house_value=round(float(prediction), 2),
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
