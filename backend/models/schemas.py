from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class UserBase(BaseModel):
    email: str
    display_name: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str

class FuelPrice(BaseModel):
    station_name: str
    fuel_type: str
    price_per_liter: float
    location: str
    updated_at: datetime

class TollFee(BaseModel):
    toll_name: str
    vehicle_class: int
    fee: float

class TripRequest(BaseModel):
    origin: str
    destination: str
    vehicle_efficiency: float  # km per liter
    fuel_type: str

class TripResponse(BaseModel):
    distance_km: float
    estimated_duration_min: float
    total_fuel_cost: float
    total_toll_fees: float
    total_estimated_cost: float
    gas_stations_on_route: List[str]

class GasStation(BaseModel):
    id: str
    name: str
    address: str
    latitude: float
    longitude: float
    brands: List[str]
    current_prices: Optional[dict] = None
