import pandas as pd
import numpy as np

rows = 5000

data = {
    "age": np.random.randint(18, 70, rows),
    "bmi": np.random.uniform(18, 35, rows),
    "sleep_hours": np.random.randint(4, 9, rows),
    "exercise_level": np.random.randint(1, 5, rows),
    "sugar_intake": np.random.randint(1, 5, rows),
    "stress_level": np.random.randint(1, 10, rows),
    "screen_time": np.random.randint(2, 12, rows)
}

df = pd.DataFrame(data)

df["diabetes_risk"] = (
    (df["bmi"] > 28) &
    (df["sleep_hours"] < 6) &
    (df["exercise_level"] < 2)
).astype(int)

df.to_csv("health_dataset.csv", index=False)

print("Dataset Created")
