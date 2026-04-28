from fastapi import APIRouter
from ..models.schemas import FuelPrice
from typing import List
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[FuelPrice])
async def get_fuel_prices(location: str = "Metro Manila"):
    # Mock data for fuel prices
    return [
        FuelPrice(
            station_name="Shell Edsa",
            fuel_type="Diesel",
            price_per_liter=58.50,
            location=location,
            updated_at=datetime.now()
        ),
        FuelPrice(
            station_name="Petron Quezon Ave",
            fuel_type="Gasoline 95",
            price_per_liter=64.20,
            location=location,
            updated_at=datetime.now()
        )
    ]
