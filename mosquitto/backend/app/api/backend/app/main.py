from fastapi import FastAPI # pyright: ignore[reportMissingImports]
from fastapi.middleware.cors import CORSMiddleware # pyright: ignore[reportMissingImports]
from .api import v1, ws # pyright: ignore[reportMissingImports]
from .mqtt_bridge import MQTTBridge # pyright: ignore[reportMissingImports]
from .db import async_engine, Base # pyright: ignore[reportMissingImports]
import asyncio

app = FastAPI(
    title="Galtia Smart Agrivoltaic System API",
    description="Backend API for the Galtia Smart Agrivoltaic System",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(v1.router, prefix="/api/v1", tags=["api"])
app.include_router(ws.router, prefix="/ws", tags=["websocket"])

@app.on_event("startup")
async def startup_event():
    # Create database tables
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Start MQTT bridge
    mqtt_bridge = MQTTBridge()
    mqtt_bridge.start()

@app.get("/")
async def root():
    return {
        "message": "Welcome to Galtia Smart Agrivoltaic System API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2025-10-29T12:00:00Z"}