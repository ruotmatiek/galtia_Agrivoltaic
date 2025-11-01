import paho.mqtt.client as mqtt # type: ignore
import json
import time
import random
from datetime import datetime

# MQTT Configuration
MQTT_BROKER = "localhost"
MQTT_PORT = 1883

# Create MQTT client
client = mqtt.Client()

def connect_mqtt():
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
        else:
            print(f"Failed to connect, return code {rc}")

    client.on_connect = on_connect
    client.connect(MQTT_BROKER, MQTT_PORT)

def publish_telemetry():
    msg_count = 0
    
    while True:
        time.sleep(2)  # Publish every 2 seconds
        
        # Simulate soil moisture sensor
        soil_moisture = round(random.uniform(0.2, 0.6), 2)
        soil_msg = {
            "sensor_id": "soil-01",
            "value": soil_moisture,
            "unit": "m³/m³",
            "timestamp": datetime.now().isoformat()
        }
        client.publish("farm/field1/sensor/soil", json.dumps(soil_msg))
        print(f"Published soil moisture: {soil_moisture} m³/m³")
        
        # Simulate temperature sensor
        temperature = round(random.uniform(25, 35), 1)
        temp_msg = {
            "sensor_id": "temp-01",
            "value": temperature,
            "unit": "°C",
            "timestamp": datetime.now().isoformat()
        }
        client.publish("farm/field1/sensor/temperature", json.dumps(temp_msg))
        print(f"Published temperature: {temperature} °C")
        
        # Simulate humidity sensor
        humidity = round(random.uniform(40, 80), 1)
        humidity_msg = {
            "sensor_id": "humidity-01",
            "value": humidity,
            "unit": "%",
            "timestamp": datetime.now().isoformat()
        }
        client.publish("farm/field1/sensor/humidity", json.dumps(humidity_msg))
        print(f"Published humidity: {humidity} %")
        
        # Simulate solar output
        solar_output = round(random.uniform(5, 10), 1)
        solar_msg = {
            "sensor_id": "solar-01",
            "output": solar_output,
            "unit": "kWh",
            "timestamp": datetime.now().isoformat()
        }
        client.publish("farm/field1/solar/output", json.dumps(solar_msg))
        print(f"Published solar output: {solar_output} kWh")
        
        # Simulate battery state of charge
        battery_soc = round(random.uniform(70, 100), 1)
        battery_msg = {
            "sensor_id": "battery-01",
            "soc": battery_soc,
            "unit": "%",
            "timestamp": datetime.now().isoformat()
        }
        client.publish("farm/field1/battery/soc", json.dumps(battery_msg))
        print(f"Published battery SOC: {battery_soc} %")
        
        msg_count += 1
        print(f"--- Published {msg_count} message sets ---\n")

def run():
    connect_mqtt()
    client.loop_start()
    publish_telemetry()

if __name__ == "__main__":
    run()