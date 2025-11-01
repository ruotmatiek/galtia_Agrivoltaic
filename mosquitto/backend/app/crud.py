try:
    from sqlalchemy.ext.asyncio import AsyncSession  # type: ignore
except Exception:
    # Fallback when sqlalchemy.ext.asyncio is not available (e.g., older SQLAlchemy)
    from sqlalchemy.orm import Session as AsyncSession  # type: ignore
from sqlalchemy import select # type: ignore
from . import models, schemas

async def create_telemetry_meta(db: AsyncSession, telemetry: schemas.TelemetryCreate):
    db_telemetry = models.TelemetryMeta(
        sensor_id=telemetry.sensor_id,
        value=telemetry.value,
        ts=telemetry.ts
    )
    db.add(db_telemetry)
    await db.commit()
    await db.refresh(db_telemetry)
    return db_telemetry

async def get_recent_telemetry(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.TelemetryMeta)
        .order_by(models.TelemetryMeta.ts.desc())
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()

async def create_farm(db: AsyncSession, farm: schemas.FarmCreate):
    db_farm = models.Farm(**farm.dict())
    db.add(db_farm)
    await db.commit()
    await db.refresh(db_farm)
    return db_farm

async def get_farms(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Farm).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def create_sensor(db: AsyncSession, sensor: schemas.SensorCreate):
    db_sensor = models.Sensor(**sensor.dict())
    db.add(db_sensor)
    await db.commit()
    await db.refresh(db_sensor)
    return db_sensor

async def get_sensors(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Sensor).offset(skip).limit(limit)
    )
    return result.scalars().all()