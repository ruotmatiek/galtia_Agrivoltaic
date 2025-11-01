from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text # type: ignore
from sqlalchemy.sql import func # type: ignore
from .db import Base

class Farm(Base):
    __tablename__ = "farms"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    owner = Column(String(100))
    location = Column(String(200))
    size_hectares = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Sensor(Base):
    __tablename__ = "sensors"
    
    id = Column(Integer, primary_key=True, index=True)
    sensor_id = Column(String(50), unique=True, index=True)
    farm_id = Column(Integer, index=True)
    type = Column(String(50))  # soil_moisture, temperature, humidity, solar, battery
    model = Column(String(100))
    location = Column(String(200))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class TelemetryMeta(Base):
    __tablename__ = "telemetry_meta"
    
    id = Column(Integer, primary_key=True, index=True)
    sensor_id = Column(String(50), index=True)
    value = Column(Float)
    ts = Column(DateTime(timezone=True))
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())