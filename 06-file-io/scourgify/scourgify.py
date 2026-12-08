import csv
import sys

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_path = sys.argv[1]
output_path = sys.argv[2]

try:
    with open(input_path) as infile:
        students = []
        for row in csv.DictReader(infile):
            last, first = row["name"].split(",")
            students.append({"first": first.strip(), "last": last.strip(), "house": row["house"]})
except FileNotFoundError:
    sys.exit(f"Could not read {input_path}")

with open(output_path, "w", newline="") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
    writer.writeheader()
    writer.writerows(students)
