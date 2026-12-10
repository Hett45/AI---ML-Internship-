"""
 Task 1: On Titanic: add FamilySize, IsAlone (1/0), and AgeGroup ('Child'/<18, 'Adult'/18-60, 'Senior'>60). 
"""
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

df["FamilySize"] = df["sibsp"] + df["parch"] + 1

df["IsAlone"] = (df["FamilySize"] == 1).astype(int)

df["AgeGroup"] = pd.Series(
    pd.NA, index=df.index, dtype="string"
)

df.loc[df["age"] < 18, "AgeGroup"] = "Child"

df.loc[df["age"].between(18, 60), "AgeGroup"] = "Adult"

df.loc[df["age"] > 60, "AgeGroup"] = "Senior"

print("----- UPDATED TITANIC DATASET -----")

print(df[[
    "name",
    "age",
    "sibsp",
    "parch",
    "FamilySize",
    "IsAlone",
    "AgeGroup"
]].head(10))

print("\n----- AGE GROUP DISTRIBUTION -----")
print(df["AgeGroup"].value_counts())

print("\nMissing AgeGroup Values:", df["AgeGroup"].isnull().sum())