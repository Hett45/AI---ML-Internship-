"""
 Task 5: From a 6×4 student marks DataFrame, select students where ALL 4 subject marks exceed 60. 
"""

import pandas as pd

data = {
    "Name": ["Riya", "Aarav", "Om", "Mira", "Kabir", "Diya"],
    "Math": [78, 65, 90, 60, 71, 55],
    "Science": [85, 72, 88, 75, 69, 90],
    "English": [91, 58, 95, 82, 88, 70],
    "Hindi": [67, 80, 76, 90, 64, 80]
}

df = pd.DataFrame(data)

subjects = ["Math", "Science", "English", "Hindi"]

mask = (df[subjects] > 60).all(axis=1)

result = df[mask]

print("Original DataFrame:")
print(df)

print("\nStudents Scoring Above 60 in ALL Subjects:")
print(result)

print("\nNumber of Qualifying Students:", len(result))