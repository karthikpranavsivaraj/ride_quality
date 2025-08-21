import csv
import ast

input_file = "tiruppur_coimbatore_route.csv"
output_file = "tiruppur_coimbatore_route_fixed.csv"

with open(input_file, 'r', newline='') as infile, open(output_file, 'w', newline='') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = ["Latitude", "Longitude"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        # Parse the longitude column string to list and take only longitude value
        lon_lat_str = row["Longitude"]
        lon_lat_list = ast.literal_eval(lon_lat_str)  # Convert string to list
        longitude = lon_lat_list[0]  # First value is longitude

        # Write fixed row
        writer.writerow({
            "Latitude": row["Latitude"],
            "Longitude": longitude
        })

print(f"Fixed CSV saved as {output_file}")
