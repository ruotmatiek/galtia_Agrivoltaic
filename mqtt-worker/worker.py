import paho.mqtt.client as mqtt # pyright: ignore[reportMissingImports]
import json
import requests # type: ignore
import os
from datetime import datetime

MQTT_BROKER = os.getenv("MQTT_BROKER", "mosquitto")
MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))
BACKEND_HOST = os.getenv("BACKEND_HOST", "http://backend:8000")

def on_connect(client, userdata, flags, rc):
    print(f"MQTT Worker connected with result code {rc}")
    # Subscribe to all farm sensor topics
    client.subscribe("farm/+/sensor/+")
    client.subscribe("farm/+/solar/+")
    client.subscribe("farm/+/battery/+")

def on_message(client, userdata, msg):
    try:
        print(f"Received message on topic: {msg.topic}")
        payload = json.loads(msg.payload.decode())
        
        # Process based on topic pattern
        if "sensor" in msg.topic:
            process_sensor_data(msg.topic, payload)
        elif "solar" in msg.topic:
            process_solar_data(msg.topic, payload)
        elif "battery" in msg.topic:
            process_battery_data(msg.topic, payload)
            
    except Exception as e:
        print(f"Error processing message: {e}")

def process_sensor_data(topic: str, payload: dict):
    """Process soil moisture, temperature, humidity sensors"""
    sensor_type = "soil_moisture" if "soil" in topic else "temperature" if "temp" in topic else "humidity"
    
    telemetry_data = {
        "sensor_id": payload.get("sensor_id", "unknown"),
        "type": sensor_type,
        "ts": datetime.now().isoformat(),
        "value": payload.get("value", 0.0)
    }
    
    # Send to backend API
    try:
        response = requests.post(
            f"{BACKEND_HOST}/api/v1/telemetry",
            json=telemetry_data,
            timeout=5
        )
        if response.status_code == 200:
            print(f"Successfully sent {sensor_type} data to backend")
        else:
            print(f"Failed to send data: {response.status_code}")
    except Exception as e:
        print(f"Error sending to backend: {e}")

def process_solar_data(topic: str, payload: dict):
    """Process solar panel data"""
    telemetry_data = {
        "sensor_id": payload.get("sensor_id", "solar-01"),
        "type": "solar_output",
        "ts": datetime.now().isoformat(),
        "value": payload.get("output", 0.0)
    }
    
    try:
        response = requests.post(
            f"{BACKEND_HOST}/api/v1/telemetry",
            json=telemetry_data,
            timeout=5
        )
        if response.status_code == 200:
            print("Successfully sent solar data to backend")
    except Exception as e:
        print(f"Error sending solar data: {e}")

def process_battery_data(topic: str, payload: dict):
    """Process battery state of charge data"""
    telemetry_data = {
        "sensor_id": payload.get("sensor_id", "battery-01"),
        "type": "battery_soc",
        "ts": datetime.now().isoformat(),
        "value": payload.get("soc", 0.0)
    }
    
    try:
        response = requests.post(
            f"{BACKEND_HOST}/api/v1/telemetry",
            json=telemetry_data,
            timeout=5
        )
        if response.status_code == 200:
            print("Successfully sent battery data to backend")
    except Exception as e:
        print(f"Error sending battery data: {e}")

def main():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    
    try:
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        print("MQTT Worker started successfully")
        client.loop_forever()
    except Exception as e:
        print(f"Failed to connect to MQTT broker: {e}")

if __name__ == "__main__":
    main()