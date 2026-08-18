import json
import random
from datetime import datetime, timedelta

random.seed(42)

categories = ["Electronics", "Furniture", "Clothing", "Grocery", "Books"]
statuses = ["Completed", "Pending", "Cancelled", "Processing"]
regions = ["North", "South", "East", "West"]
tags_pool = ["new", "priority", "online", "retail", "discount", "return", "bulk"]

records = []
start = datetime(2026, 1, 1)

# 1,065 normal records
for i in range(1, 1066):
    dt = start + timedelta(minutes=i * 37)

    record = {
        "id": f"REC-{i:05d}",
        "event_timestamp": dt.isoformat(),
        "category": random.choice(categories),
        "status": random.choice(statuses),
        "region": random.choice(regions),
        "metrics": {
            "value_a": round(random.uniform(10, 1000), 2),
            "value_b": random.randint(1, 500)
        },
        "tags": random.sample(tags_pool, random.randint(1, 6)),
        "sub_category": random.choice(["A", "B", "C", "D"])
    }

    # Missing nested key in >5% records
    if i <= 70:
        record["metrics"].pop(random.choice(["value_a", "value_b"]))

    # Optional field missing
    if i % 9 == 0:
        record.pop("sub_category")

    records.append(record)

# 35 malformed/null records
for i in range(35):
    if i % 3 == 0:
        records.append(None)

    elif i % 3 == 1:
        records.append({})

    else:
        records.append({
            "event_timestamp": datetime(2026, 1, 1).isoformat(),
            "category": random.choice(categories),
            "status": random.choice(statuses),
            "region": random.choice(regions),
            "metrics": {
                "value_a": round(random.uniform(10, 1000), 2),
                "value_b": random.randint(1, 500)
            },
            "tags": random.sample(tags_pool, random.randint(1, 4))
        })

random.shuffle(records)

with open("data/records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, indent=2)

print(f"Created records.json with {len(records)} records.")