"""
Task 3: Add a rank column to a 10-student marks DataFrame (rank 1=best). Try all 5 rank methods and compare results for tied students. 
"""

import pandas as pd

df = pd.DataFrame({
    "Name": ["Riya", "Aarav", "Om", "Mira", "Kabir",
             "Diya", "Tara", "Neha", "Jay", "Isha"],
    "Marks": [88, 95, 76, 95, 88, 62, 76, 95, 50, 88]
})

df["Average"] = df["Marks"].rank(method="average", ascending=False)

df["Min"] = df["Marks"].rank(method="min", ascending=False)

df["Max"] = df["Marks"].rank(method="max", ascending=False)

df["First"] = df["Marks"].rank(method="first", ascending=False)

df["Dense"] = df["Marks"].rank(method="dense", ascending=False)

print("----- STUDENT RANKING -----")
print(df.to_string(index=False))