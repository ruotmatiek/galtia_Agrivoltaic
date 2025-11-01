# Copilot / AI agent instructions for Galtia Agrivoltaic_App

Short, actionable knowledge to make an AI coding agent productive in this repo.

1) Big-picture architecture
- Docker compose orchestrates 5 main services: `mosquitto` (MQTT broker), `postgres`, `influxdb`, `backend` (FastAPI), `mqtt-worker` (Python MQTT consumer), and `frontend` (Vite React). See `docker-compose.yml`.
- Data flow: devices publish MQTT messages -> Mosquitto broker -> `mqtt-worker` or `backend` MQTT bridge subscribes -> telemetry POSTed to backend `/api/v1/telemetry` -> stored in Postgres (SQLAlchemy models) and optionally pushed to InfluxDB.

2) Key files and responsibilities (use these when making changes)
- `mqtt-worker/worker.py` — subscribes to `farm/+/sensor/+`, `farm/+/solar/+`, `farm/+/battery/+`, transforms messages and POSTS to backend `BACKEND_HOST/api/v1/telemetry`.
- `mqtt-worker/publish_simulator.py` — local simulator used in development to publish realistic topics/payloads.
- `mosquitto/backend/app/api/backend/app/v1.py` (and nearby `api/ws.py`) — FastAPI endpoints for telemetry, farms, sensors and a mock `system-status`.
- `mosquitto/backend/app/mqtt_bridge.py` — an internal MQTT bridge example that subscribes and can write to DB.
- `mosquitto/config/.../backend/app/models.py` and `.../schemas.py` — database models and Pydantic schemas; payload shapes are defined here (TelemetryCreate: sensor_id, type, ts, value).
- `docker-compose.yml` — canonical dev/run commands, environment variables and service names. Prefer this for full-stack runs.

3) Environment & conventions
- Services refer to each other by Docker Compose service names: e.g. MQTT_BROKER=mosquitto, BACKEND_HOST=http://backend:8000.
- MQTT topic conventions: farm/{field}/sensor/{type} (soil, temperature, humidity), farm/{field}/solar/output, farm/{field}/battery/soc.
- Telemetry payload shape: match `TelemetryCreate` in `schemas.py`:
  - sensor_id: string
  - type: string (e.g. "soil_moisture", "solar_output")
  - ts: ISO-8601 timestamp
  - value: float

4) Development & debugging workflows (concrete)
- Full stack (recommended): from repo root (PowerShell):
  docker-compose up --build
- Run just the MQTT worker locally:
  cd mqtt-worker
  python -m venv .venv; .\.venv\Scripts\Activate; pip install -r requirements.txt
  python worker.py
- Run simulator to send test telemetry locally (connects to localhost:1883):
  cd mqtt-worker
  python publish_simulator.py
- Run backend (if not using Docker): use the backend package requirements in `mosquitto/config/.../backend/requirements.txt` and start FastAPI with uvicorn; otherwise use Docker Compose.

5) Common edits & patterns
- Adding a new telemetry type: update `mqtt-worker/worker.py` (subscribe / detection logic), add or reuse a `type` string matching backend schemas, and ensure the backend `schemas.py`/`crud.py` accept/store the new data if the DB needs schema changes.
- When changing schemas/models: update SQLAlchemy models (see `models.py` under backend config), then update Alembic migration if the project uses it (requirements include Alembic in `mosquitto/config/.../backend/requirements.txt`). In development the app auto-creates tables on startup (`main.py` startup event).

6) Tests & verification (repo patterns)
- Manual quick test: run the simulator to publish messages and observe logs in `mqtt-worker` and backend `/api/v1/telemetry` (or call GET /api/v1/telemetry). Dashboard in `mqtt-worker/Dashboard.jsx` fetches `/api/v1/telemetry` for recent readings.
- Look at console output of `mosquitto` and `backend` in Docker Compose for connection and subscription logs.

7) Integration touchpoints to watch for
- Environment variables in `docker-compose.yml` (DB connection strings, INFLUX_TOKEN, MQTT_BROKER) — changes here must align across services.
- `BACKEND_HOST` used by `mqtt-worker` for POSTing telemetry.
- Pydantic schema versions matter: backend uses Pydantic v2 patterns (see `pydantic`/`pydantic-settings` in backend requirements).

8) Useful examples to copy/edit
- To simulate a soil telemetry message (topic + payload):
  Topic: `farm/field1/sensor/soil`
  Payload: {"sensor_id":"soil-01","value":0.34,"unit":"m³/m³","timestamp":"2025-10-29T12:00:00Z"}
- To POST telemetry directly to backend (example JSON matching `TelemetryCreate`):
  {"sensor_id":"soil-01","type":"soil_moisture","ts":"2025-10-29T12:00:00Z","value":0.34}

9) When to ask the user (guidance for agents)
- If a change touches DB schema, ask whether to create Alembic migrations or allow the app to auto-create tables during startup.
- If a new external service is needed (e.g., auth, cloud MQTT), ask for credentials and whether to add secrets to Docker Compose or to CI.

If anything above is unclear or you want additions (CI, tests, or specific developer scripts), tell me which area to expand and I'll iterate.
