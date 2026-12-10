#  Task 2.3.2: Create a 4×4 matrix of zeros and then set the diagonal elements to 1 (without using np.eye). Hint: use indexing with range(). 

import numpy as np

matrix = np.zeros((4, 4), dtype=int)

for i in range(4):
    matrix[i, i] = 1

print("4×4 Matrix:")
print(matrix)