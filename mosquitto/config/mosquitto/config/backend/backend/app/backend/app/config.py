from pydantic_settings import BaseSettings # type: ignore
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://postgres:postgres@postgres:5432/galtia"
    influx_url: str = "http://influxdb:8086"
    influx_token: str = "admin123"
    influx_org: str = "galtia"
    influx_bucket: str = "telemetry"
    mqtt_broker: str = "mosquitto"
    mqtt_port: int = 1883
    secret_key: str = "supersecretkey"
    
    class Config:
        env_file = ".env"

settings = Settings()