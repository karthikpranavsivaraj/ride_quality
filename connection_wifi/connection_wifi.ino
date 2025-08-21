#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

const char* ssid = "karthik";     
const char* password = "12345678";

const char* mqtt_server = "192.168.137.1";  // <-- your laptop IP
const int mqtt_port = 1883;

WiFiClient espClient;
PubSubClient client(espClient);

void setup_wifi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(1000);
    Serial.print(".");
  }
  Serial.println("WiFi connected, IP: " + WiFi.localIP().toString());
}

void reconnect() {
  while (!client.connected()) {
    if (client.connect("ESP32Client")) {
      Serial.println("MQTT connected");
    } else {
      Serial.print("Failed, rc=");
      Serial.println(client.state());
      delay(2000);
    }
  }
}

void setup() {
  Serial.begin(115200);
  setup_wifi();
  client.setServer(mqtt_server, mqtt_port);
}

void loop() {
  if (!client.connected()) reconnect();
  client.loop();

  // Create a JSON object
  StaticJsonDocument<256> doc;
  doc["deviceId"] = "scooter_001";
  doc["timestamp"] = "2025-08-20T19:30:00";

  JsonObject accel = doc.createNestedObject("sensor").createNestedObject("accel");
  accel["x"] = 0.12; accel["y"] = -0.05; accel["z"] = 9.81;

  JsonObject gyro = doc["sensor"].createNestedObject("gyro");
  gyro["x"] = 0.01; gyro["y"] = 0.02; gyro["z"] = -0.03;

  JsonObject location = doc.createNestedObject("location");
  location["lat"] = 12.9716;
  location["lon"] = 77.5946;

  char buffer[256];
  size_t n = serializeJson(doc, buffer);

  client.publish("scooter/data", buffer, n);
  Serial.println("Published data to MQTT");

  delay(5000); // send every 5 sec
}
