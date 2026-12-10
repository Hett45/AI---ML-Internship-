"""
Task 10. Boolean masks
Use temps = np.array([22, 35, 31, 18, 40, 27, 38, 15]). Print: (a) the mask of days above 30, (b) the temperatures of those hot days, (c) how many hot days there are, (d) the mean of the hot days, (e) a copy of temps where every value below 20 is set to 20 (print both arrays), (f) an array of "Hot" or "Mild" labels using np.where (hot means above 30).

"""

import numpy as np

temps = np.array([22, 35, 31, 18, 40, 27, 38, 15])

# (a) Create a Boolean mask for temperatures above 30

mask = temps > 30

# (b) Extract hot-day temperatures

hot_days = temps[mask]

# (c) Count hot days

hot_count = np.sum(mask)

# (d) Calculate mean temperature of hot days

hot_mean = hot_days.mean()

# (e) Create a copy and replace values below 20 with 20

updated_temps = temps.copy()
updated_temps[updated_temps < 20] = 20

# (f) Classify temperatures using np.where

labels = np.where(temps > 30, "Hot", "Mild")

print("Original Temperatures:", temps)

print("\n(a) Boolean Mask:")
print(mask)

print("\n(b) Hot Day Temperatures:")
print(hot_days)

print("\n(c) Number of Hot Days:", hot_count)

print("\n(d) Average of Hot Days:", hot_mean)

print("\n(e) Temperature Correction:")
print("Original Array:", temps)
print("Updated Array:", updated_temps)

print("\n(f) Temperature Labels:")
print(labels)