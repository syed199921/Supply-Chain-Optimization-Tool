from fastapi import FastAPI
from backend.data_processing import load_dataset, summarize_dataset
from backend.ai_model import generate_forecast

app = FastAPI(title="Supply Chain Optimization API")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/dataset-summary")
def dataset_summary():
    df = load_dataset()
    return summarize_dataset(df)

@app.get("/forecast")
def forecast():
    df = load_dataset()
    return generate_forecast(df)
