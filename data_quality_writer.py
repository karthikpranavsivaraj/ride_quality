import mysql.connector
import csv

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "karthik2005",
    "database": "riders_data"
}

csv_filename = "tiruppur_coimbatore_route_with_quality.csv"

# Connect to MySQL
conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

# Create table if not exists
create_table_query = """
CREATE TABLE IF NOT EXISTS RoutePoints (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Latitude DOUBLE NOT NULL,
    Longitude DOUBLE NOT NULL,
    QualityScore INT NOT NULL
);
"""
cursor.execute(create_table_query)

# Read CSV and prepare data
with open(csv_filename, mode='r', newline='') as file:
    reader = csv.DictReader(file)
    rows = [(float(row["Latitude"]), float(row["Longitude"]), int(row["QualityScore"])) for row in reader]

# Insert data in batches
insert_query = "INSERT INTO RoutePoints (Latitude, Longitude, QualityScore) VALUES (%s, %s, %s)"
cursor.executemany(insert_query, rows)
conn.commit()

print(f"Inserted {cursor.rowcount} records into RoutePoints table.")

# Close connection
cursor.close()
conn.close()
