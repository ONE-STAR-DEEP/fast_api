from fastapi import APIRouter
from fastapi import Query
from app.models.schemas import TrafficInput
from app.services.traffic_service import predict_traffic

from app.services.traffic_service import get_traffic_city


router = APIRouter()

@router.post("/predict")
def predict(data: TrafficInput):
    result = predict_traffic(data.rank, data.max_tci)
    return {
        "traffic_level": result
    }

@router.get("/city")
def get_city(city: str = Query(...)):
    data = get_traffic_city(city)
    return {
        "city": city,
        "data": data
    }