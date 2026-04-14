# schemas.py

from pydantic import BaseModel

class PollutionInput(BaseModel):
    co: float
    ozone: float
    no2: float
    aqi: float
    
class TrafficInput(BaseModel):
    rank: float
    max_tci: float
    
class PopulationInput(BaseModel):
    pop2020: float
    pop2010: float
    pop2000: float
    pop1990: float
    pop1980: float
    pop1970: float
    area: float
    density: float