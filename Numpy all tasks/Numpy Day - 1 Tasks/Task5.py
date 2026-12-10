"""
Task 5. Attribute report
Create a = np.arange(1, 25).reshape(2, 3, 4). Print ndim, shape, size, dtype, itemsize, nbytes and the shape of a.T. Check that size * itemsize equals nbytes. How many layers, rows and columns does the array have?

"""

import numpy as np

a = np.arange(1, 25).reshape(2, 3, 4)

print("Original Array:")
print(a)

print("\n----- ARRAY ATTRIBUTES -----")

print("Dimensions (ndim):", a.ndim)
print("Shape:", a.shape)
print("Total Elements (size):", a.size)
print("Data Type (dtype):", a.dtype)
print("Memory per Element (itemsize):", a.itemsize, "bytes")
print("Total Memory (nbytes):", a.nbytes)
print("Transpose Shape:", a.T.shape)

print("\n----- MEMORY VERIFICATION -----")

print("Size x Itemsize:", a.size * a.itemsize)
print("Nbytes:", a.nbytes)
print("Are They Equal?", a.size * a.itemsize == a.nbytes)

print("\n----- ARRAY STRUCTURE -----")
print("Layers:", a.shape[0])
print("Rows:", a.shape[1])
print("Columns:", a.shape[2])