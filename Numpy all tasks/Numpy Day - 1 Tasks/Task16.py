"""
Task 16. Reshape
Create a = np.arange(24). Reshape it to (4, 6), (2, 3, 4) and (8, -1) and print the shapes. Try (5, 5) and read the error. Then with b = a.reshape(4, 6): run r = b.ravel(); r[0] = 100 and print b[0, 0] and a[0]. Are you surprised? Next run f = b.flatten(); f[1] = 200 and print b[0, 1]. Finally, for x = np.array([1, 2, 3]), print the shapes of x[:, np.newaxis] and x[np.newaxis, :].

"""

import numpy as np

a = np.arange(24)

arr1 = a.reshape(4, 6)
arr2 = a.reshape(2, 3, 4)
arr3 = a.reshape(8, -1)

print("----- RESHAPING -----")

print("Shape (4, 6):", arr1.shape)
print("Shape (2, 3, 4):", arr2.shape)
print("Shape (8, -1):", arr3.shape)


print("\n----- INVALID RESHAPE -----")

try:
    arr4 = a.reshape(5, 5)
except ValueError as e:
    print("Error:", e)


print("\n----- RAVEL -----")

b = a.reshape(4, 6)

r = b.ravel()
r[0] = 100

print("b[0, 0]:", b[0, 0])
print("a[0]:", a[0])


print("\n----- FLATTEN -----")

f = b.flatten()
f[1] = 200

print("b[0, 1]:", b[0, 1])
print("Flattened Array:", f)


print("\n----- NEWAXIS -----")

x = np.array([1, 2, 3])

column_vector = x[:, np.newaxis]
row_vector = x[np.newaxis, :]

print("Original Shape:", x.shape)
print("Column Vector Shape:", column_vector.shape)
print("Row Vector Shape:", row_vector.shape)