"""
Task 17. Memory and precision
Create a64 = np.random.rand(1_000_000) and a32 = a64.astype(np.float32). Print the nbytes of both. Time squaring each. Print np.float32(0.1) and np.float64(0.1) with 20 decimals (use an f-string with :.20f). Then add one million copies of 0.1 in float32 and in float64: np.full(1_000_000, 0.1, dtype=np.float32).sum() and the float64 version. Which type would you choose for training a model, and why?

"""

import numpy as np
import time

a64 = np.random.rand(1_000_000)

a32 = a64.astype(np.float32)

# PART 1: Compare Memory Consumption

print("----- MEMORY COMPARISON -----")

print("float64 Memory:", a64.nbytes, "bytes")
print("float32 Memory:", a32.nbytes, "bytes")

# PART 2: Compare Execution Speed

start = time.perf_counter()
result64 = a64 ** 2
time64 = time.perf_counter() - start

start = time.perf_counter()
result32 = a32 ** 2
time32 = time.perf_counter() - start

print("\n----- SPEED COMPARISON -----")

print(f"float64 Squaring Time: {time64:.6f} seconds")
print(f"float32 Squaring Time: {time32:.6f} seconds")

# PART 3: Compare Floating-Point Precision

print("\n----- FLOATING-POINT PRECISION -----")

print(f"float32 (0.1): {np.float32(0.1):.20f}")
print(f"float64 (0.1): {np.float64(0.1):.20f}")

# PART 4: Add One Million Copies of 0.1

sum32 = np.full(1_000_000, 0.1, dtype=np.float32).sum()

sum64 = np.full(1_000_000, 0.1, dtype=np.float64).sum()

print("\n----- ACCUMULATION COMPARISON -----")

print(f"float32 Sum: {sum32:.15f}")
print(f"float64 Sum: {sum64:.15f}")

print("Expected Mathematical Sum:", 100_000.0)