import csv
with open("animal_tableff.csv") as f:
    rows = list(csv.DictReader(f))
print(len(rows), "animals")
print(rows[0])

fliers = []
for r in rows:
    if r["Can fly?"] == "yes":
        fliers.append(r)

print(len(fliers))

for r in fliers:
    print(r["Animal"])

withfur = []
for x in rows:
    if x["Has fur or hair?"] == "yes":
        withfur.append(x)

for x in withfur:
    print(x["Animal"])

print(len(withfur))




