from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import pollution, traffic, population

from app.services.pollution_service import load_model
from app.services.traffic_service import load_traffic_model
from app.services.population_service import load_population_model

app = FastAPI()

@app.on_event("startup")
def startup():
    load_model()
    load_traffic_model()
    load_population_model()


# CORS (for Next.js frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(pollution.router, prefix="/pollution", tags=["Pollution"])
app.include_router(traffic.router, prefix="/traffic", tags=["Traffic"])
app.include_router(population.router, prefix="/population", tags=["Population"])