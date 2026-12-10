# Task 2.3.3: Generate an array of 20 evenly-spaced values between 0 and 2π (np.pi). Compute sin of each value. 

import numpy as np

arr = np.linspace(0, 2 * np.pi, 20)

sin_values = np.sin(arr)

print("Original Array:")
print(arr)

print("\nSine Values:")
print(sin_values)