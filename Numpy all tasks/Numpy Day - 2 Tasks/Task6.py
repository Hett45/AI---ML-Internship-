"""
Task 6. Centre and standardise
Use data = np.array([[10, 20, 30, 40], [12, 22, 34, 46], [8, 18, 26, 38]], dtype=float). (a) Subtract each row's mean from that row using keepdims=True, and print the mean of each row afterwards. (b) Standardise each column so that it has mean 0 and standard deviation 1, and verify with np.allclose. (c) Repeat (a) without keepdims=True and read the error. Explain the shapes involved.

"""

import numpy as np

data = np.array([
    [10, 20, 30, 40],
    [12, 22, 34, 46],
    [8, 18, 26, 38]
], dtype=float)

# (a) Row-wise Mean Subtraction

row_means = data.mean(axis=1, keepdims=True)

centered = data - row_means

print("----- ROW-WISE CENTRING -----")
print("Original Data:")
print(data)

print("\nRow Means:")
print(row_means)

print("\nCentered Data:")
print(centered)

print("\nNew Row Means:")
print(centered.mean(axis=1))

# (b) Column-wise Standardisation

col_means = data.mean(axis=0, keepdims=True)
col_stds = data.std(axis=0, keepdims=True)

standardised = (data - col_means) / col_stds

print("\n----- COLUMN-WISE STANDARDISATION -----")
print("Standardised Data:")
print(np.round(standardised, 3))

print("\nNew Column Means:")
print(standardised.mean(axis=0))

print("New Column Standard Deviations:")
print(standardised.std(axis=0))

print("\nVerification:")
print("Mean is zero:", np.allclose(standardised.mean(axis=0), 0))
print("Standard deviation is one:",
      np.allclose(standardised.std(axis=0), 1))

# (c) Repeat Without keepdims=True

print("\n----- WITHOUT KEEPdims -----")

row_means = data.mean(axis=1)

print("Data Shape:", data.shape)
print("Row Means Shape:", row_means.shape)

try:
    result = data - row_means
    print(result)

except ValueError as e:
    print("Broadcasting Error:", e)