"""
 Task 1: Create a 5-student DataFrame with columns: Name, Age, Math, Science, English. Calculate and add a Total column. 
"""

import pandas as pd

data = {
    "Name": ["Riya", "Aarav", "Om", "Mira", "Kabir"],
    "Age": [21, 22, 20, 21, 23],
    "Math": [88, 72, 95, 77, 65],
    "Science": [92, 80, 85, 82, 70],
    "English": [79, 75, 90, 85, 68]
}

df = pd.DataFrame(data)

df["Total"] = df["Math"] + df["Science"] + df["English"]

print("Student DataFrame:")
print(df)