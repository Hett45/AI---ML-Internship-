"""
Task 16. Vectorise it
Create x = np.random.rand(500_000). Calculate x**2 + 2*x + 1 for every item twice: (a) with a for loop that appends to a list, and (b) with one NumPy expression. Time both, confirm they match with np.allclose, and print how many times faster NumPy is.

"""

import numpy as np
import time

x = np.random.rand(500_000)

# (a) Using a Python For Loop

loop_result = []

start = time.perf_counter()

for value in x:
    loop_result.append(value**2 + 2*value + 1)

loop_time = time.perf_counter() - start

# (b) Using NumPy Vectorisation

start = time.perf_counter()

numpy_result = x**2 + 2*x + 1

numpy_time = time.perf_counter() - start

# (c) Verify Both Results

match = np.allclose(loop_result, numpy_result)

# (d) Calculate Performance Difference

speed_ratio = loop_time / numpy_time

print("----- PERFORMANCE COMPARISON -----")

print(f"Python Loop Time: {loop_time:.6f} seconds")
print(f"NumPy Time: {numpy_time:.6f} seconds")

print("\n----- VERIFICATION -----")
print("Both Results Match:", match)

print("\n----- SPEED COMPARISON -----")
print(f"NumPy is {speed_ratio:.2f}x faster than Python Loop.")