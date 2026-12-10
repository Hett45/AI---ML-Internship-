"""
 Task 3: Use df.fillna(df.mean()) to fill all numeric nulls at once. Then use df.fillna(df.mode().iloc[0]) for non-numeric nulls. 
"""
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Riya", "Aarav", "Om", "Mira", None],
    "City": ["Surat", "Pune", "Surat", None, "Surat"],
    "Math": [80, np.nan, 90, np.nan, 100],
    "Science": [70, 75, np.nan, 85, 90]
})

print("Original DataFrame:")
print(df)


# PART 1: Fill numeric columns using mean
df = df.fillna(df.mean(numeric_only=True))

print("\nAfter Mean Imputation:")
print(df)


# PART 2: Fill remaining missing values using mode
df = df.fillna(df.mode().iloc[0])

print("\nAfter Mode Imputation:")
print(df)


# PART 3: Verify missing values
print("\nRemaining Missing Values:")
print(df.isnull().sum())