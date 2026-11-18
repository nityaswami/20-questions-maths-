import csv
with open("animal_tableff.csv") as f:
    rows = list(csv.DictReader(f))
print(len(rows), "animals")
print(rows[0])

for r in rows:
    if r["Can fly?"] == "yes":
        print(r["Animal"])

