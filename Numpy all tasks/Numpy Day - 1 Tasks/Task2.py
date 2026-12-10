"""
Task 2. Speed race
Create the numbers 0 to 999,999 as a Python list and as a NumPy array. Square every number: use a list comprehension for the list and array ** 2 for the array. Time both with time.perf_counter() and print how many times faster NumPy is. Check that the last squared value is the same in both.
Warning: use one million, not one hundred million. A list that large can crash your laptop.
Hint: take the time before and after each calculation and subtract.
Answer:-
import time
# Speed benchmark
n = 1000000
big_list = list(range(n))
t = time.time()
squared_list = [x**2 for x in big_list]
print(f"List: {time.time()-t:.4f}s")
big_arr = np.arange(n)
t = time.time()
squared_arr = big_arr**2
print(f"NumPy: {time.time()-t:.4f}s") # ~100x faster

"""

import numpy as np
import time

n = 1_000_000

big_list = list(range(n))
big_arr = np.arange(n)

start = time.perf_counter()

squared_list = [x ** 2 for x in big_list]

end = time.perf_counter()

list_time = end - start

start = time.perf_counter()

squared_arr = big_arr ** 2

end = time.perf_counter()

numpy_time = end - start

speed_ratio = list_time / numpy_time


print("----- Performance Comparison -----")

print(f"Python List Time: {list_time:.6f} seconds")
print(f"NumPy Array Time: {numpy_time:.6f} seconds")

print(f"\nNumPy is {speed_ratio:.2f}x faster than Python List.")

print("\n----- RESULT VERIFICATION -----")

print("Last Squared Value (List):", squared_list[-1])
print("Last Squared Value (NumPy):", squared_arr[-1])

print("Both Results Equal:", squared_list[-1] == squared_arr[-1])