from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class VehicleBase(BaseModel):
    license_plate: str

class VehicleCreate(VehicleBase):
    brand: Optional[str]
    model: Optional[str]
    color: Optional[str]

class Vehicle(VehicleCreate):
    id: int
    class Config:
        orm_mode = True

class ObservationCreate(BaseModel):
    license_plate: str
    timestamp: datetime
    latitude: float
    longitude: float

class Observation(BaseModel):
    id: int
    timestamp: datetime
    latitude: float
    longitude: float
    vehicle: Vehicle
    class Config:
        orm_mode = True
