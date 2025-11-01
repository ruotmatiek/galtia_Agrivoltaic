import paho.mqtt.client as mqtt # type: ignore
import json
from datetime import datetime
from .config import settings # type: ignore

class MQTTBridge:
    def __init__(self):
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        
    def on_connect(self, client, userdata, flags, rc):
        print(f"Connected to MQTT broker with result code {rc}")
        client.subscribe("farm/+/sensor/+#")
        
    def on_message(self, client, userdata, msg):
        try:
            payload = json.loads(msg.payload.decode())
            print(f"Received message on {msg.topic}: {payload}")
            
            # Here you would process the telemetry data
            # and store it in the database
            self.process_telemetry(msg.topic, payload)
            
        except Exception as e:
            print(f"Error processing MQTT message: {e}")
    
    def process_telemetry(self, topic: str, payload: dict):
        # Process different types of telemetry data
        print(f"Processing telemetry: {topic} -> {payload}")
        
    def connect(self):
        self.client.connect(settings.mqtt_broker, settings.mqtt_port, 60)
        
    def start(self):
        self.connect()
        self.client.loop_start()
        
    def stop(self):
        self.client.loop_stop()