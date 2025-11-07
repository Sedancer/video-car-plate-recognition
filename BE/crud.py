from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Vehicle, Observation
from schemas import ObservationCreate
from datetime import datetime

async def get_or_create_vehicle(session: AsyncSession, license_plate: str, brand=None, model=None, color=None):
    result = await session.execute(select(Vehicle).where(Vehicle.license_plate == license_plate))
    vehicle = result.scalar_one_or_none()
    if vehicle is None:
        vehicle = Vehicle(
            license_plate=license_plate,
            brand=brand,
            model=model,
            color=color
        )
        session.add(vehicle)
        await session.commit()
        await session.refresh(vehicle)
    return vehicle

async def create_observation(session: AsyncSession, obs: ObservationCreate):
    vehicle = await get_or_create_vehicle(session, obs.license_plate)
    observation = Observation(
        vehicle_id=vehicle.id,
        timestamp=obs.timestamp,
        latitude=obs.latitude,
        longitude=obs.longitude
    )
    session.add(observation)
    await session.commit()
    await session.refresh(observation)
    return observation
