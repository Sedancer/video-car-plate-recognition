from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VehicleBase(BaseModel):
    license_plate: str
    brand: Optional[str] = None
    model: Optional[str] = None
    color: Optional[str] = None

class VehicleCreate(VehicleBase):
    pass

class Vehicle(VehicleBase):
    id: int
    class Config:
        orm_mode = True

class ObservationBase(BaseModel):
    timestamp: datetime
    latitude: float
    longitude: float

class ObservationCreate(ObservationBase):
    license_plate: str  # потрібен для створення запису + авто

class Observation(ObservationBase):
    id: int
    vehicle: Vehicle
    class Config:
        orm_mode = True
