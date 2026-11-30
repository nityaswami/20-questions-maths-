import random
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


def filter_animals(animals, question, answer):
    matching = []
    for x in animals:
        if x[question] == answer:
            matching.append(x)
    return matching 
print(len(filter_animals(rows, "Can fly?", "yes")))
print(len(filter_animals(rows, "Has fur or hair?", "yes")))
print(len(filter_animals(rows, "Can fly?", "no")))

def count_yes(animals, question):
    return len(filter_animals(animals, question, "yes"))

questions = list(rows[0].keys())[1:]
print(questions)

for q in questions:
    print(q, count_yes(rows, q))

def gap(animals, question):
    return abs(len(animals) / 2 - count_yes(animals, question))
print(gap(rows, "Is a mammal?"))           
print(gap(rows, "Has stripes or spots?"))  

def best_question(animals, questions):
    best = questions[0]
    for q in questions:
        if gap(animals, q) < gap(animals,best):
            best = q 
    return best
print(best_question(rows, questions))

def play_game(secret):
    remaining = rows
    count = 0
    while len(remaining)> 1:
        q = best_question(remaining, questions)
        answer = secret[q]
        remaining = filter_animals(remaining, q, answer)
        count = count + 1
    return count
print(play_game(rows[0]))

counts = []
for r in rows:
    counts.append(play_game(r))
print(counts)
print(sum(counts)/len(counts))
print(max(counts))


#experiment-2  random question baseline
print(random.choice(["is a mammal?", "can fly?", "has feathers?"]))

#used (random asker shouldnt ask the same question twice so i kept a list of questions asked already and removed used ones)
#wasted(random question cant split in half, so and hat counds as an asked question)

def play_random_game(secret):
    remaining = rows
    unused  = list(questions)
    count = 0 
    while len(remaining)  > 1:
        q = random.choice(unused)
        unused.remove(q)
        answer = secret[q]
        remaining = filter_animals(remaining, q, answer)
        count = count + 1

    return count 
print(play_random_game(rows[0]))

results = []
for r in rows:
    for i in range(100):
        results.append(play_random_game(r))

print(sum(results) / len(results))
print(max(results))
print(min(results))