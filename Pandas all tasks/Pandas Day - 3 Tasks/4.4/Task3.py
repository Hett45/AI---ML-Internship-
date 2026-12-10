"""
 Task 3: Filter: female passengers in 1st class who survived. Print count and average fare. 
"""
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

filtered = df[
    (df["sex"] == "female") &
    (df["pclass"] == 1) &
    (df["survived"] == 1)
]

count = len(filtered)
average_fare = filtered["fare"].mean()

print("Filtered Passengers:")
print(filtered[["sex", "pclass", "survived", "fare"]])

print("\nTotal Passengers:", count)
print("Average Fare:", round(average_fare, 2))