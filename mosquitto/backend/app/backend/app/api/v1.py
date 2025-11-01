from fastapi import APIRouter, Depends, HTTPException # type: ignore
from sqlalchemy.ext.asyncio import AsyncSession # type: ignore
from typing import List
from .. import crud, schemas, models # pyright: ignore[reportMissingImports]
from ..db import get_db # type: ignore

router = APIRouter()

@router.post("/telemetry", response_model=schemas.TelemetryResponse)
async def create_telemetry(
    telemetry: schemas.TelemetryCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.create_telemetry_meta(db, telemetry)

@router.get("/telemetry", response_model=List[schemas.TelemetryResponse])
async def read_telemetry(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    telemetry = await crud.get_recent_telemetry(db, skip=skip, limit=limit)
    return telemetry

@router.post("/farms", response_model=schemas.FarmResponse)
async def create_farm(
    farm: schemas.FarmCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.create_farm(db, farm)

@router.get("/farms", response_model=List[schemas.FarmResponse])
async def read_farms(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    farms = await crud.get_farms(db, skip=skip, limit=limit)
    return farms

@router.post("/sensors", response_model=schemas.SensorResponse)
async def create_sensor(
    sensor: schemas.SensorCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.create_sensor(db, sensor)

@router.get("/sensors", response_model=List[schemas.SensorResponse])
async def read_sensors(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    sensors = await crud.get_sensors(db, skip=skip, limit=limit)
    return sensors

@router.get("/system-status")
async def get_system_status():
    # Mock system status - in production, this would query real data
    return {
        "solar_energy_today": 7.8,
        "battery_soc": 92.0,
        "soil_moisture": 0.34,
        "temperature": 32.0,
        "humidity": 56.0,
        "irrigation_status": True,
        "last_updated": "2025-10-29T12:00:00Z"
    }