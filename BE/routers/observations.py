from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from schemas import ObservationCreate, Observation
from typing import List
from crud import create_observation, delete_observation
from models import Observation as ObservationModel
from sqlalchemy.future import select

router = APIRouter()

@router.post("/observations", response_model=Observation)
async def add_observation(obs: ObservationCreate, session: AsyncSession = Depends(get_session)):
    return await create_observation(session, obs)

@router.get("/observations", response_model=List[Observation])
async def get_all_observations(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(ObservationModel).join(ObservationModel.vehicle))
    return result.scalars().all()

@router.delete("/observations/{obs_id}")
async def remove_observation(obs_id: int, session: AsyncSession = Depends(get_session)):
    success = await delete_observation(session, obs_id)
    if not success:
        raise HTTPException(status_code=404, detail="Observation not found")
    return {"detail": "Deleted successfully"}
