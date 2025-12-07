# backend/main.py

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any
import pickle
import numpy as np
from fastapi.middleware.cors import CORSMiddleware
import os


# CARGA DEL MODELO FINAL

RUTA_MODELO = os.path.join(os.path.dirname(__file__), "model.pkl")

with open(RUTA_MODELO, "rb") as f:
    model = pickle.load(f)

FEATURES = [
    "age", "gender", "height", "weight",
    "ap_hi", "ap_lo",
    "chol", "gluc",
    "smoke", "alco", "active",
    "bmi"
]

# DEFINICIÓN DE LA API

app = FastAPI(
    title="API Riesgo Cardiovascular",
    description="Backend para predicción de riesgo cardiovascular (cardio_train).",
    version="1.0.0",
)

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ESQUEMA DE ENTRADA

class Paciente(BaseModel):
    age: float       # años
    gender: float    # 1 = hombre, 2 = mujer
    height: float    # cm
    weight: float    # kg
    ap_hi: float     # presión sistólica
    ap_lo: float     # presión diastólica
    chol: float      # 1 normal, 2 alto, 3 muy alto
    gluc: float      # 1 normal, 2 alto, 3 muy alto
    smoke: float     # 0 no, 1 sí
    alco: float      # 0 no, 1 sí
    active: float    # 0 no, 1 sí


# ENDPOINTS BÁSICOS

@app.get("/")
def root():
    return {"mensaje": "API de riesgo cardiovascular funcionando correctamente."}


@app.get("/health")
def health():
    return {"status": "ok", "modelo_cargado": True}



# PREDICCIÓN

UMBRAL_RIESGO = 0.25

@app.post("/predecir")
def predecir(paciente: Paciente) -> Dict[str, Any]:
    datos = paciente.dict()

    altura_m = datos["height"] / 100.0
    bmi = datos["weight"] / (altura_m ** 2) if altura_m > 0 else 0.0

    x = np.array([[
        datos["age"],
        datos["gender"],
        datos["height"],
        datos["weight"],
        datos["ap_hi"],
        datos["ap_lo"],
        datos["chol"],
        datos["gluc"],
        datos["smoke"],
        datos["alco"],
        datos["active"],
        bmi
    ]])

    proba = float(model.predict_proba(x)[0, 1])
    pred_bin = int(proba >= UMBRAL_RIESGO)

    if proba < 0.20:
        nivel = "Riesgo bajo"
    elif proba < 0.40:
        nivel = "Riesgo moderado bajo"
    elif proba < 0.70:
        nivel = "Riesgo moderado"
    else:
        nivel = "Riesgo alto"

    return {
        "entrada": datos,
        "probabilidad_enfermedad": proba,
        "prediccion": pred_bin,
        "nivel_riesgo": nivel,
        "umbral_usado": UMBRAL_RIESGO,
    }
