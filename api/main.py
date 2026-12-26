import joblib
import pandas as pd 
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Kidney Health Prediction API") 
model = joblib.load("models/best_kidney_model.pkl")

class KidneyData(BaseModel):
    age: Optional[float] = None
    bp: Optional[float] = None
    sg: Optional[float] = None
    al: Optional[float] = None
    su: Optional[float] = None

    rbc: Optional[str] = None
    pc: Optional[str] = None
    pcc: Optional[str] = None
    ba: Optional[str] = None

    bgr: Optional[float] = None
    bu: Optional[float] = None
    sc: Optional[float] = None
    sod: Optional[float] = None
    pot: Optional[float] = None

    hemo: Optional[float] = None
    pcv: Optional[float] = None
    wc: Optional[float] = None
    rc: Optional[float] = None

    htn: Optional[str] = None
    dm: Optional[str] = None
    cad: Optional[str] = None
    appet: Optional[str] = None
    pe: Optional[str] = None
    ane: Optional[str] = None
    
@app.get("/")
def home():
    return {"message": "Kidney Prediction API is Running"}

@app.post("/predict")
def predict(data: KidneyData):
    input_data = pd.DataFrame([data.model_dump()])
    input_data["age_group"] = pd.cut(
        input_data["age"],
        bins=[0, 18, 40, 60, 120],
        labels=["Child", "Young", "Adult", "Senior"]
    )

    prediction = int(model.predict(input_data)[0])
    probability = float(model.predict_proba(input_data)[0][1])
    label = "CKD" if prediction == 1 else "Not CKD"

    return {
        "prediction": label,
        "probability_ckd": round(probability, 4),
        "message": "Educational model output, not a medical diagnosis."
    }