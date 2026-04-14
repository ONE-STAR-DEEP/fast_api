# pollution.py

from fastapi import APIRouter, Query
from app.models.schemas import PollutionInput
from app.services.pollution_service import predict_pollution
from app.services.pollution_service import get_city_data

router = APIRouter()

@router.post("/predict")
def predict(data: PollutionInput):
    result = predict_pollution(data)
    return {
        "predicted_pm25": result
    }

@router.get("/city")
def get_city(city: str = Query(...)):
    data = get_city_data(city)
    return {
        "city": city,
        "data": data
    }