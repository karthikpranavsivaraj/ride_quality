import paho.mqtt.client as mqtt
import mysql.connector
import json

# MySQL database configuration (change as needed)
DB_CONFIG = {
    "host": "localhost",
    "user": 'root',         # your MySQL username
    "password": 'karthik2005', # your MySQL password
    "database": "riders_data"     # database name
}


def init_db():
    conn = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    cursor = conn.cursor()

    # Create database if it does not exist
    #cursor.execute("CREATE DATABASE IF NOT EXISTS riders_data")
    conn.commit()
    cursor.close()
    conn.close()

    # Now connect to the rides database
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS ride_data (
        id INT AUTO_INCREMENT PRIMARY KEY,
        scooter_id VARCHAR(50),
        timestamp VARCHAR(50),
        accel_x DOUBLE, accel_y DOUBLE, accel_z DOUBLE,
        gyro_x DOUBLE, gyro_y DOUBLE, gyro_z DOUBLE,
        lat DOUBLE, lon DOUBLE
    )''')

    conn.commit()
    cursor.close()
    conn.close()


def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    query = """INSERT INTO ride_data 
        (scooter_id, timestamp, accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z, lat, lon)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

    values = (
        data.get("deviceId"), data.get("timestamp"),
        data["sensor"]["accel"]["x"], data["sensor"]["accel"]["y"], data["sensor"]["accel"]["z"],
        data["sensor"]["gyro"]["x"], data["sensor"]["gyro"]["y"], data["sensor"]["gyro"]["z"],
        data["location"]["lat"], data["location"]["lon"]
    )
    
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()

    print(f"Stored data from scooter {data.get('deviceId')}")


if __name__ == "__main__":
    init_db()
    client = mqtt.Client()
    client.on_message = on_message
    client.connect("localhost", 1883, 60)
    client.subscribe("scooter/data")
    print("Server listening on topic 'scooter/data'...")
    client.loop_forever()
