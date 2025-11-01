from pydantic import BaseModel # pyright: ignore[reportMissingImports]
from datetime import datetime
from typing import Optional, List

class TelemetryBase(BaseModel):
    sensor_id: str
    type: str
    ts: datetime
    value: float

class TelemetryCreate(TelemetryBase):
    pass

class TelemetryResponse(TelemetryBase):
    id: int
    recorded_at: datetime
    
    class Config:
        from_attributes = True

class FarmBase(BaseModel):
    name: str
    owner: Optional[str] = None
    location: Optional[str] = None
    size_hectares: Optional[float] = None

class FarmCreate(FarmBase):
    pass

class FarmResponse(FarmBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class SensorBase(BaseModel):
    sensor_id: str
    farm_id: int
    type: str
    model: Optional[str] = None
    location: Optional[str] = None

class SensorCreate(SensorBase):
    pass

class SensorResponse(SensorBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class SystemStatus(BaseModel):
    solar_energy_today: float
    battery_soc: float
    soil_moisture: float
    temperature: float
    humidity: float
    irrigation_status: bool
    last_updated: datetime