from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models import Vehicle, Observation
from schemas import ObservationCreate, VehicleCreate

async def get_or_create_vehicle(session: AsyncSession, plate: str) -> Vehicle:
    result = await session.execute(select(Vehicle).where(Vehicle.license_plate == plate))
    vehicle = result.scalar_one_or_none()
    if vehicle is None:
        vehicle = Vehicle(license_plate=plate)
        session.add(vehicle)
        await session.commit()
        await session.refresh(vehicle)
    return vehicle

async def create_observation(session: AsyncSession, obs_data: ObservationCreate) -> Observation:
    vehicle = await get_or_create_vehicle(session, obs_data.license_plate)
    obs = Observation(
        vehicle_id=vehicle.id,
        timestamp=obs_data.timestamp,
        latitude=obs_data.latitude,
        longitude=obs_data.longitude
    )
    session.add(obs)
    await session.commit()
    await session.refresh(obs)
    return obs

async def update_vehicle_info(session: AsyncSession, plate: str, data: VehicleCreate):
    result = await session.execute(select(Vehicle).where(Vehicle.license_plate == plate))
    vehicle = result.scalar_one_or_none()
    if not vehicle:
        return None
    vehicle.brand = data.brand
    vehicle.model = data.model
    vehicle.color = data.color
    await session.commit()
    await session.refresh(vehicle)
    return vehicle

async def delete_observation(session: AsyncSession, obs_id: int) -> bool:
    result = await session.execute(select(Observation).where(Observation.id == obs_id))
    obs = result.scalar_one_or_none()
    if obs:
        await session.delete(obs)
        await session.commit()
        return True
    return False
