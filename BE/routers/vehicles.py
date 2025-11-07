from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import VehicleCreate, Vehicle
from crud import update_vehicle_info
from database import get_session

router = APIRouter()

@router.put("/vehicles/{plate}", response_model=Vehicle)
async def update_vehicle(plate: str, data: VehicleCreate, session: AsyncSession = Depends(get_session)):
    result = await update_vehicle_info(session, plate, data)
    if not result:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return result
