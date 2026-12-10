# Task 2.3.1: Create a 1D array of integers from 5 to 50 in steps of 5. Print its shape and dtype.
 
import numpy as np

arr = np.arange(5, 51, 5)

print("Array:", arr)

print("Shape:", arr.shape)
print("Data Type:", arr.dtype)