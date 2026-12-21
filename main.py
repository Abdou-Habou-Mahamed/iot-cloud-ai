
import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API de prédiction IoT")

model = joblib.load("modele_iot.pkl")

class DonneesIoT(BaseModel):
    temperature: float
    humidite: float

@app.get("/")
def accueil():
    return {
        "message": "Bienvenue dans notre API IoT"
    }

@app.post("/predict")
def predire(donnees: DonneesIoT):

    entree = pd.DataFrame([{
        "temperature": donnees.temperature,
        "humidite": donnees.humidite
    }])

    prediction = model.predict(entree)

    return {
        "temperature": donnees.temperature,
        "humidite": donnees.humidite,
        "etat": prediction[0]
    }
