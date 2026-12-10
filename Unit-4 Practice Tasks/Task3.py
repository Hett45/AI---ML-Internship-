"""
Task 3. Default and keyword arguments
Write def power(base, exp=2): that returns base ** exp. Predict first, then run: power(5), power(2, 10), power(exp=3, base=4). Finally call power(exp=3) and read the error. Explain in one sentence what the error means.
"""

def power(base, exp=2):
    return base ** exp


print("power(5):", power(5))

print("power(2, 10):", power(2, 10))

print("power(exp=3, base=4):", power(exp=3, base=4))

try:
    print("power(exp=3):", power(exp=3))
except TypeError as e:
    print("Error:", e)