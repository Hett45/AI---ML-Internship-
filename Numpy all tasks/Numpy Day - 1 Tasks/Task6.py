"""
Task 6. Data type detective
Predict first, then run each:
•	(a) np.array([72, 85.5, 90]). What dtype?
•	(b) np.array([1, "two", 3.0]). What dtype?
•	(c) np.array([1.9, 2.7, -1.9], dtype=int). What values?
•	(d) np.arange(1_000_000). Print the dtype and nbytes, then convert to int32 and compare nbytes.
•	(e) Bonus: np.array([100, 120], dtype=np.int8) + np.int8(100). What happens, and why does it matter?
"""

import numpy as np

a = np.array([72, 85.5, 90])

print("(a) Array:", a)
print("Data Type:", a.dtype)


b = np.array([1, "two", 3.0])

print("\n(b) Array:", b)
print("Data Type:", b.dtype)


c = np.array([1.9, 2.7, -1.9], dtype=int)

print("\n(c) Array:", c)
print("Data Type:", c.dtype)


d = np.arange(1_000_000)

print("\n(d) Original Data Type:", d.dtype)
print("Original Memory:", d.nbytes, "bytes")

d32 = d.astype(np.int32)

print("Converted Data Type:", d32.dtype)
print("Converted Memory:", d32.nbytes, "bytes")

print("Memory Saved:", d.nbytes - d32.nbytes, "bytes")


e = np.array([100, 120], dtype=np.int8) + np.int8(100)

print("\n(e) Result:", e)
print("Data Type:", e.dtype)