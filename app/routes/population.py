
from fastapi import Query
from app.services.population_service import get_population_city
from fastapi import APIRouter
from app.models.schemas import PopulationInput
from app.services.population_service import predict_growth

router = APIRouter()

@router.post("/predict")
def predict(data: PopulationInput):
    result = predict_growth(data)
    return {
        "growth_prediction": result
    }

@router.get("/city")
def get_city(city: str = Query(...)):
    data = get_population_city(city)
    return {
        "city": city,
        "data": data
    }