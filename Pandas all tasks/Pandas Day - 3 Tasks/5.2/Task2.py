"""
Task 2: Create a DataFrame with intentional NaN values. Compare dropna(), fillna(0), fillna(mean), and interpolate() — show the result of each. 
"""

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Riya", "Aarav", "Om", "Mira", "Kabir"],
    "Math": [80, np.nan, 90, np.nan, 100],
    "Science": [70, 75, np.nan, 85, 90]
})

print("----- ORIGINAL DATAFRAME -----")
print(df)


print("\n----- DROPNA -----")
print(df.dropna())


print("\n----- FILLNA WITH ZERO -----")
print(df.fillna(0))


print("\n----- FILLNA WITH MEAN -----")
print(df.fillna(df.mean(numeric_only=True)))


print("\n----- INTERPOLATION -----")
print(df.interpolate())