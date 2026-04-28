from fastapi import APIRouter
from ..services.trip_service import TripService

router = APIRouter()

@router.get("/")
async def get_nearby_gas_stations(lat: float, lon: float):
    return await TripService.get_gas_stations(lat, lon)
