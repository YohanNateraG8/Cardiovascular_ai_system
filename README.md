# Cardiovascular AI System (Riesgo Cardiovascular)

Sistema de predicción de riesgo cardiovascular usando Machine Learning, integrado con un **backend en FastAPI** y un **frontend web** para ingresar datos y obtener la probabilidad + nivel de riesgo.

Incluye:
* Entrenamiento y evaluación del modelo en notebook
* Modelo exportado (`model.pkl`) para consumo desde el backend
* Interfaz web simple (HTML/CSS/JS) conectada al endpoint `/predecir`

## Estructura del proyecto
- `backend/` -> API FastAPI + `model.pkl` + `requirements.txt`
- `frontend/` -> `index.html`, `styles.css`, `app.js`
- `dataset/` -> `cardio_train.csv`
- `notebook/` -> `heart.ipynb` (EDA, entrenamiento, métricas, SHAP, export)

## Requisitos
- Python 3.10+ (recomendado)
- Dependencias en `backend/requirements.txt`

## Cómo ejecutar (Backend)

Abrir la terminal
``` bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
# .venv\Scripts\activate    # Windows

pip install -r requirements.txt
uvicorn main:app --reload
```
## Cómo ejecutar (Frontend)
Abrir otra terminal
``` bash
cd frontend
python -m http.server 5500
```
Abrir en Chrome/Firefox/Edge
``` bash
http://127.0.0.1:5500/
```
## Prueba Backend
Abrir Postman

POST 
``` bash 
http://127.0.0.1:8000/predecir
```
Body - raw - Content-Type: application/json

## Valores para prueba (FRONTEND - BACKEND)

Caso bajo
``` bash
{
  "age": 25,
  "gender": 2,
  "height": 170,
  "weight": 60,
  "ap_hi": 110,
  "ap_lo": 70,
  "chol": 1,
  "gluc": 1,
  "smoke": 0,
  "alco": 0,
  "active": 1
}
```
Caso medio
``` bash
{
  "age": 50,
  "gender": 1,
  "height": 170,
  "weight": 82,
  "ap_hi": 135,
  "ap_lo": 85,
  "chol": 2,
  "gluc": 1,
  "smoke": 0,
  "alco": 0,
  "active": 1
}
```
Caso alto (crítico)
``` bash
{
  "age": 62,
  "gender": 1,
  "height": 165,
  "weight": 95,
  "ap_hi": 180,
  "ap_lo": 110,
  "chol": 3,
  "gluc": 3,
  "smoke": 1,
  "alco": 1,
  "active": 0
}
```


