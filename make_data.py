import csv
import random
from datetime import date, timedelta

items = {"Atta 5kg": 250, "Chawal 5kg": 400, "Tel 1L": 180,
         "Chai 250g": 120, "Biscuit": 20}
cities = ["Hyderabad", "Pune", "Jabalpur", "Bhopal"]

rows = []
start = date(2026, 11, 1)

for i in range(500):
    day = start + timedelta(days=random.randint(0, 29))
    item = random.choice(list(items))
    qty = random.randint(1, 10)
    price = items[item]
    city = random.choice(cities)
    rows.append([day, item, qty, price, city])

with open("sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "item", "qty", "price", "city"])
    writer.writerows(rows)

print("sales.csv ban gayi:", len(rows), "rows")