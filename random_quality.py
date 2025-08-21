import csv
import random

input_filename = "tiruppur_coimbatore_route_fixed.csv"
output_filename = "tiruppur_coimbatore_route_with_quality.csv"

with open(input_filename, mode='r', newline='') as infile, \
     open(output_filename, mode='w', newline='') as outfile:

    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ["QualityScore"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)

    writer.writeheader()

    for row in reader:
        # Assign random quality score between 0 and 100
        row["QualityScore"] = random.randint(0, 100)
        writer.writerow(row)

print(f"Saved updated data with quality scores to {output_filename}")
