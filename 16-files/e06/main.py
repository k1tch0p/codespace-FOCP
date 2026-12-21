import csv
with open("points.csv", encoding="utf-8", newline="") as file:
    total = 0
    for row in csv.DictReader(file):
        total = total + int(row["points"])
    print(total)