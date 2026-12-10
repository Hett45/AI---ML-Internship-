"""
Task 7. Distance matrix
Use points = np.array([1, 4, 9, 12, 20]). (a) Build the 5 by 5 matrix whose entry [i, j] is the distance |points[i] - points[j]|, with no loops. (b) Check that the matrix is symmetric and that its diagonal is all zeros. (c) Harder: for every point, find its nearest other point. Hint: make a float copy, fill its diagonal with np.inf using np.fill_diagonal, then use argmin(axis=1).

"""

import numpy as np

points = np.array([1, 4, 9, 12, 20])

# (a) Build the 5×5 Distance Matrix

distance_matrix = np.abs(
    points[:, np.newaxis] - points[np.newaxis, :]
)

print("----- DISTANCE MATRIX -----")
print(distance_matrix)

# (b) Verify Symmetry and Diagonal

is_symmetric = np.allclose(distance_matrix, distance_matrix.T)

diagonal_zero = np.all(np.diag(distance_matrix) == 0)

print("\n----- VERIFICATION -----")
print("Is Matrix Symmetric?", is_symmetric)
print("Is Diagonal All Zeros?", diagonal_zero)

# (c) Find Nearest Other Point

nearest_distances = distance_matrix.astype(float).copy()

np.fill_diagonal(nearest_distances, np.inf)

nearest_indices = nearest_distances.argmin(axis=1)

nearest_points = points[nearest_indices]

minimum_distances = nearest_distances.min(axis=1)

print("\n----- NEAREST NEIGHBOURS -----")

print("Original Points:", points)
print("Nearest Point Indices:", nearest_indices)
print("Nearest Points:", nearest_points)
print("Nearest Distances:", minimum_distances)