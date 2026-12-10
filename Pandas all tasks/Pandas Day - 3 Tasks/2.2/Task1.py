"""
 Task 1: Create a Series of 7 temperatures (float) with days of the week as index. Find the hottest and coldest day using .idxmax() and .idxmin(). 
"""

import pandas as pd

days = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]

temperatures = pd.Series(
    [30.5, 32.0, 29.8, 31.5, 33.2, 28.9, 30.1],
    index=days,
    dtype=float
)

print("Weekly Temperatures:")
print(temperatures)

hottest_day = temperatures.idxmax()
coldest_day = temperatures.idxmin()

print("\nHottest Day:", hottest_day)
print("Hottest Temperature:", temperatures.max())

print("\nColdest Day:", coldest_day)
print("Coldest Temperature:", temperatures.min())