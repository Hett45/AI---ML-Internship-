"""
Task 9. The view trap
Predict first, then run:
•	(a) a = np.arange(10); s = a[2:6]; s[0] = 99; then print(a).
•	(b) c = a[2:6].copy(); c[0] = -5; then print(a).
•	(c) b = a[a > 5]; b[0] = -1; then print(a).
•	(d) Repeat (a) with a Python list and a list slice. Compare.
•	(e) Use np.shares_memory(a, s) to check. Which kinds of indexing give views and which give copies?

"""

import numpy as np

# (a) NumPy Slicing — View

a = np.arange(10)

s = a[2:6]
s[0] = 99

print("(a) After modifying the view:")
print("Original Array:", a)
print("Sliced Array:", s)

# (b) NumPy Copy

c = a[2:6].copy()
c[0] = -5

print("\n(b) After modifying the copy:")
print("Original Array:", a)
print("Copied Array:", c)

# (c) Boolean Indexing — Copy

b = a[a > 5]
b[0] = -1

print("\n(c) After modifying Boolean Indexed Array:")
print("Original Array:", a)
print("Filtered Array:", b)

# (d) Python List Slicing

numbers = list(range(10))

list_slice = numbers[2:6]
list_slice[0] = 99

print("\n(d) Python List Slicing:")
print("Original List:", numbers)
print("Sliced List:", list_slice)

# (e) Check Shared Memory

print("\n(e) Memory Sharing:")

print("a and s share memory:", np.shares_memory(a, s))
print("a and c share memory:", np.shares_memory(a, c))
print("a and b share memory:", np.shares_memory(a, b))