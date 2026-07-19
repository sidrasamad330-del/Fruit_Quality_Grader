import pandas as pd
import random

data = []

for i in range(200):
    quality = random.choice(["Excellent", "Good", "Average", "Poor"])

    if quality == "Excellent":
        weight = random.randint(170, 220)
        diameter = round(random.uniform(8.5, 10.5), 1)
        color = random.randint(9, 10)
        sweetness = random.randint(9, 10)
        firmness = random.randint(8, 10)
        ripeness = 1

    elif quality == "Good":
        weight = random.randint(145, 169)
        diameter = round(random.uniform(7.5, 8.4), 1)
        color = random.randint(7, 8)
        sweetness = random.randint(7, 8)
        firmness = random.randint(6, 8)
        ripeness = 1

    elif quality == "Average":
        weight = random.randint(120, 144)
        diameter = round(random.uniform(6.5, 7.4), 1)
        color = random.randint(5, 6)
        sweetness = random.randint(5, 6)
        firmness = random.randint(4, 6)
        ripeness = random.choice([0, 1])

    else:
        weight = random.randint(80, 119)
        diameter = round(random.uniform(5.0, 6.4), 1)
        color = random.randint(2, 4)
        sweetness = random.randint(2, 4)
        firmness = random.randint(2, 4)
        ripeness = 0

    data.append([
        weight,
        diameter,
        color,
        sweetness,
        firmness,
        ripeness,
        quality
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Weight",
        "Diameter",
        "ColorScore",
        "Sweetness",
        "Firmness",
        "Ripeness",
        "Quality"
    ]
)

df.to_csv("dataset.csv", index=False)

print("✅ 200-row dataset created successfully!")