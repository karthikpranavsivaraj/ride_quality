import requests
import csv

url = "http://router.project-osrm.org/route/v1/driving/77.3411,11.1085;76.9558,11.0168"
params = {
    "overview": "full",
    "geometries": "geojson"
}

response = requests.get(url, params=params)
data = response.json()

if response.status_code == 200 and 'routes' in data:
    coords = data['routes'][0]['geometry']['coordinates']  # List of [lon, lat]

    # Open CSV file to write the data
    with open("tiruppur_coimbatore_route.csv", mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Latitude", "Longitude"])  # Header row

        # Write each coordinate, converting from [lon, lat] to [lat, lon]
        for point in coords:
            writer.writerow([point[1], point])

    print(f"Saved {len(coords)} route points to tiruppur_coimbatore_route.csv")
else:
    print("Error fetching route data:", data)
