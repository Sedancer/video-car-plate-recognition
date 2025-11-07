from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from schemas import ObservationCreate, Observation
from crud import create_observation

router = APIRouter()

@router.post("/observations", response_model=Observation)
async def add_observation(obs: ObservationCreate, session: AsyncSession = Depends(get_session)):
    return await create_observation(session, obs)
