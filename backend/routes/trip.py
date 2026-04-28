from fastapi import APIRouter
from ..models.schemas import TripRequest, TripResponse
from ..services.trip_service import TripService

router = APIRouter()

@router.post("/calculate", response_model=TripResponse)
async def calculate_trip(request: TripRequest):
    return await TripService.calculate_trip(request)
