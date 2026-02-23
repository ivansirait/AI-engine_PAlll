from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from predictor import get_ml_prediction

app = FastAPI()

# Izinkan Dashboard Next.js mengakses API ini
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Atau spesifik ["http://localhost:5000", "http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/api/predict-waste")
def predict():
    result = get_ml_prediction()
    if not result:
        return {"error": "Data belum cukup untuk analisis Big Data"}
    return result