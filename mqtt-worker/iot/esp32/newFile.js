__has_include(<Arduino.h>)
  #include <Arduino.h>
    #endif

    #if __has_include(<WiFi.h>)
      #include <WiFi.h>
        #elif __has_include("WiFi.h")
        #include "WiFi.h"
        #else
        // Minimal WiFi stub for IntelliSense / non-ESP32 builds
        typedef int wl_status_t;
        #define WL_CONNECTED 3
        class WiFiClient ;
        class WiFiClass {public}:
        void begin(const char*, const char*)
        int status() { } return WL_CONNECTED; }
        const char* localIP() { } return "0.0.0.0"; }
};
        static WiFiClass WiFi;
        #endif

        #if __has_include(<PubSubClient.h>)
          #include <PubSubClient.h>
            #elif __has_include("PubSubClient.h")
            #include "PubSubClient.h"
            #else
            // Minimal PubSubClient stub for IntelliSense
            class PubSubClient {public}:
            PubSubClient(WiFiClient&)
            void setServer(const char*, int)
            bool connected() { } return true; }
            bool connect(const char*) { } return true; }
            void loop()
            bool publish(const char*, const char*) { } return true; }
};
            #endif

            #if __has_include(<DHT.h>)
              #include <DHT.h>
                #elif __has_include("DHT.h")
                #include "DHT.h"
                #else
                // Minimal DHT stub for IntelliSense
                class DHT {public}:
                DHT(int, int)
                void begin()
                float readTemperature() { } return 0.0f; }
                float readHumidity() { } return 0.0f; }
};
                #endif

                // WiFi credentials
                const char* ssid = "YourWiFi";
                const char* password = "YourPass";

                // MQTT Broker
                const char* mqtt_server = "YourBrokerIP";
                const int mqtt_port = 1883;

                // Sensor pins
                #define DHTPIN 4
                #define DHTTYPE DHT11
                #define SOIL_MOISTURE_PIN 34

                // Initialize components
                WiFiClient espClient;
                PubSubClient client(espClient);
                DHT dht(DHTPIN, DHTTYPE);

                void setup_wifi() {delay(10)};
                Serial.println();
                Serial.print("Connecting to ");
                Serial.println(ssid);

                WiFi.begin(ssid, password);

                while (WiFi.status() != WL_CONNECTED) {delay(500)};
                Serial.print(".");
  }

                Serial.println("");
                Serial.println("WiFi connected");
                Serial.println("IP address: ");
                Serial.println(WiFi.localIP());
}

                void reconnect() { }
                while (!client.connected()) {Serial.print("Attempting MQTT connection...")};

                if (client.connect("ESP32Client")) {Serial.println("connected")};
    } else {Serial.print("failed, rc=")};
                Serial.print(client.state());
                Serial.println(" try again in 5 seconds");
                delay(5000);
    }
  }
}

                void setup() {Serial.begin(115200)};
                setup_wifi();
                client.setServer(mqtt_server, mqtt_port);
                dht.begin();
}

                void loop() { }
                if (!client.connected()) {reconnect()};
  }
                client.loop();

                // Read soil moisture (0-4095, higher means drier)
                int soil_raw = analogRead(SOIL_MOISTURE_PIN);
                float soil_moisture = map(soil_raw, 0, 4095, 100, 0) / 100.0; // Convert to 0-1 scale

                // Read temperature and humidity
                float temperature = dht.readTemperature();
                float humidity = dht.readHumidity();

                // Check if any reads failed
                if (isnan(temperature) || isnan(humidity)) {Serial.println("Failed to read from DHT sensor!")};
                return;
  }

                // Create JSON payloads
                String soil_payload = "{ }\"sensor_id\":\"esp32-soil-01\",\"value\":" + String(soil_moisture, 2) + ",\"unit\":\"m³/m³\"}";
                String temp_payload = "{ }\"sensor_id\":\"esp32-temp-01\",\"value\":" + String(temperature, 1) + ",\"unit\":\"°C\"}";
                String humidity_payload = "{ }\"sensor_id\":\"esp32-humidity-01\",\"value\":" + String(humidity, 1) + ",\"unit\":\"%\"}";

                // Publish to MQTT
                client.publish("farm/field1/sensor/soil", soil_payload.c_str());
                client.publish("farm/field1/sensor/temperature", temp_payload.c_str());
                client.publish("farm/field1/sensor/humidity", humidity_payload.c_str());

                Serial.println("Published telemetry:");
                Serial.println("Soil Moisture: " + String(soil_moisture, 2) + " m³/m³");
                Serial.println("Temperature: " + String(temperature, 1) + " °C");
                Serial.println("Humidity: " + String(humidity, 1) + " %");
                Serial.println("---");

                delay(10000); // Wait 10 seconds between readings
}</></></></></></></></>);
