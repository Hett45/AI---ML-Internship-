"""
Task 3. Array factory
Create and print each of these with its shape: (a) the integers 5, 10, 15, ... 50, (b) five evenly spaced numbers from 0 to 1, (c) a 3 by 4 array of zeros, (d) a 2 by 3 array filled with 7, (e) a 4 by 4 identity matrix, (f) the numbers 0 to 9. Then explain in one sentence the difference between arange and linspace.

"""

import numpy as np

a = np.arange(5, 51, 5)

b = np.linspace(0, 1, 5)

c = np.zeros((3, 4))

d = np.full((2, 3), 7)

e = np.eye(4)

f = np.arange(10)


arrays = {
    "Array (a)": a,
    "Array (b)": b,
    "Array (c)": c,
    "Array (d)": d,
    "Array (e)": e,
    "Array (f)": f
}

for name, arr in arrays.items():
    print(f"\n{name}:")
    print(arr)
    print("Shape:", arr.shape)