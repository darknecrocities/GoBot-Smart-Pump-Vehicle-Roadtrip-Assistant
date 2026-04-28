from fastapi import APIRouter
from ..models.schemas import TollFee
from typing import List

router = APIRouter()

@router.get("/", response_model=List[TollFee])
async def get_toll_fees(expressway: str = "SLEX"):
    # Mock data for toll fees
    return [
        TollFee(toll_name="Nichols", vehicle_class=1, fee=214.00),
        TollFee(toll_name="Calamba", vehicle_class=1, fee=25.00)
    ]
