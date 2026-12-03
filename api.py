from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path

# Load trained model
MODEL_PATH = Path(__file__).parent / "models" / "titanic_pipeline.pkl"
model = joblib.load(MODEL_PATH)

# Create FastAPI application
app = FastAPI(
    title="Titanic Survival Prediction API",
    description="Predict whether a Titanic passenger survived.",
    version="1.0"
)

# Passenger information

class Passenger(BaseModel):
    Pclass: int
    Sex: str
    Age: float | None = None
    SibSp: int
    Parch: int
    Fare: float
    Cabin: str | None = None
    Embarked: str | None = None

@app.get("/")
def home():
    return {
        "message": "Welcome to the Titanic Survival Prediction API!"
    }


@app.post("/predict")
def predict_survival(passenger: Passenger):

    passenger_data = pd.DataFrame([passenger.model_dump()])

    prediction = int(model.predict(passenger_data)[0])

    return {
        "prediction": prediction,
        "survival_result": "Survived" if prediction == 1 else "Did Not Survive"
    }