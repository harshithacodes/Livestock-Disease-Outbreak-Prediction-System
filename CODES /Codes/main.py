import os
import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

from backend.livestock import router as livestock_router


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "cattle_disease_model.pkl"
)

model = joblib.load(MODEL_PATH)


# ==========================================
# CREATE FASTAPI APP
# ==========================================

app = FastAPI(
    title="Cattle Disease Prediction API",
    description="API for predicting cattle diseases using Machine Learning",
    version="1.0"
)


# ==========================================
# CONNECT LIVESTOCK API
# ==========================================

app.include_router(livestock_router)


# ==========================================
# INPUT DATA MODEL
# ==========================================

class CattleData(BaseModel):
    Breed: str
    Region: str
    Country: str
    Climate_Zone: str
    Management_System: str
    Age_Months: int
    Weight_kg: float
    Parity: int
    Lactation_Stage: str
    Days_in_Milk: int
    Feed_Type: str
    Feed_Quantity_kg: float
    Water_Intake_L: float
    Walking_Distance_km: float
    Grazing_Duration_hrs: float
    Rumination_Time_hrs: float
    Resting_Hours: float
    Body_Temperature_C: float
    Heart_Rate_bpm: float
    Respiratory_Rate: float
    Ambient_Temperature_C: float
    Humidity_percent: float
    Housing_Score: float
    Milk_Yield_L: float

    FMD_Vaccine: int
    Brucellosis_Vaccine: int
    HS_Vaccine: int
    BQ_Vaccine: int
    Anthrax_Vaccine: int
    IBR_Vaccine: int
    BVD_Vaccine: int
    Rabies_Vaccine: int

    Previous_Week_Avg_Yield: float
    Body_Condition_Score: float
    Milking_Interval_hrs: float

    Season: str


# ==========================================
# HOME API
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Cattle Disease Prediction API is running!"
    }


# ==========================================
# PREDICTION API
# ==========================================

@app.post("/predict")
def predict_disease(cattle: CattleData):

    # Convert input into dictionary
    cattle_dict = cattle.model_dump()

    # Convert dictionary to DataFrame
    input_data = pd.DataFrame([cattle_dict])

    # Make prediction
    prediction = model.predict(input_data)

    return {
        "predicted_disease": prediction[0]
    }
