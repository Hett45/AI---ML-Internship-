"""
Task 14. Save and load
Run np.random.seed(1) and create data = np.round(np.random.rand(20, 5), 4). Save it as data.npy with np.save and as data.csv with np.savetxt using fmt="%.4f". Load both files back, and confirm with np.allclose that both equal the original. Compare the two file sizes with os.path.getsize and print the first line of the CSV file. Finally delete both files with os.remove.

"""

import numpy as np
import os

np.random.seed(1)

data = np.round(np.random.rand(20, 5), 4)

# PART 1: Save the files

np.save("data.npy", data)

np.savetxt("data.csv", data, delimiter=",", fmt="%.4f")

# PART 2: Load both files

loaded_npy = np.load("data.npy")

loaded_csv = np.loadtxt("data.csv", delimiter=",")

# PART 3: Verify the loaded arrays

print("----- VERIFICATION -----")

print("Original Shape:", data.shape)

print("NPY Matches Original:", np.allclose(data, loaded_npy))

print("CSV Matches Original:", np.allclose(data, loaded_csv))

# PART 4: Compare file sizes

npy_size = os.path.getsize("data.npy")
csv_size = os.path.getsize("data.csv")

print("\n----- FILE SIZES -----")

print("NPY File Size:", npy_size, "bytes")
print("CSV File Size:", csv_size, "bytes")

# PART 5: Read first CSV line

print("\n----- FIRST CSV LINE -----")

with open("data.csv", "r") as file:
    first_line = file.readline().strip()

    print(first_line)

# PART 6: Delete both files

os.remove("data.npy")
os.remove("data.csv")

print("\nBoth files deleted successfully.")