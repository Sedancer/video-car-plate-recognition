from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(Integer, primary_key=True)
    license_plate = Column(String, unique=True, index=True)
    brand = Column(String)
    model = Column(String)
    color = Column(String)

    observations = relationship("Observation", back_populates="vehicle", lazy="selectin")


class Observation(Base):
    __tablename__ = "observations"
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    latitude = Column(Float)
    longitude = Column(Float)

    vehicle = relationship("Vehicle", back_populates="observations", lazy="selectin")
