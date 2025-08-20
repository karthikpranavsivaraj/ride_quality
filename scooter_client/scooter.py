import paho.mqtt.client as mqtt
import time, json, random
from datetime import datetime,timezone

BROKER = "localhost"
TOPIC = "scooter/data"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

def generate_data(device_id):
    return {
        "deviceId": device_id,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "location": {"lat": 11.0 + random.random(), "lon": 76.9 + random.random()},
        "sensor": {
            "accel": {"x": random.uniform(-1,1), "y": random.uniform(-1,1), "z": random.uniform(9,10)},
            "gyro": {"x": random.uniform(-100,100), "y": random.uniform(-100,100), "z": random.uniform(-100,100)}
        }
    }

if __name__ == "__main__":
    for i in range(10):
        payload = json.dumps(generate_data("SIM-SCOOTER-01"))
        client.publish(TOPIC, payload)
        print("Published:", payload)
        time.sleep(2)
