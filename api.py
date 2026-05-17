
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Travel Demand Analytics API Running"}

@app.get("/forecast")
def forecast():
    return {
        "destination": "Hawaii",
        "forecasted_bookings": 12450,
        "season": "Summer"
    }

@app.get("/recommendation")
def recommendation():
    return {
        "customer_id": 101,
        "recommended_destination": "Maldives",
        "confidence_score": 0.94
    }
