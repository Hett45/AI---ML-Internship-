"""
Task 2. Vectorised if-else
Use scores = np.array([45, 82, 67, 55, 91, 38, 74]). Use np.where to: (a) raise every score below 60 to 60, (b) label each score "Dist" (80 or more), "Merit" (60 to 79) or "Pass" (below 60), using a nested np.where, (c) give a 10 percent bonus to scores of 80 or more and leave the others unchanged. Print (c) as decimals and again as whole numbers with .astype(int). What is the difference?

"""

import numpy as np

scores = np.array([45, 82, 67, 55, 91, 38, 74])

# (a) Raise scores below 60 to 60
updated_scores = np.where(scores < 60, 60, scores)

# (b) Classify scores using nested np.where
grades = np.where(
    scores >= 80, "Dist",
    np.where(scores >= 60, "Merit", "Pass")
)

# (c) Give a 10% bonus to scores of 80 or more
bonus_scores = np.where(scores >= 80, scores * 1.10, scores)

whole_scores = bonus_scores.astype(int)


print("Original Scores:", scores)

print("\n(a) Updated Scores:")
print(updated_scores)

print("\n(b) Grade Classification:")
print(grades)

print("\n(c) Scores After 10% Bonus:")
print(bonus_scores)

print("\nScores as Whole Numbers:")
print(whole_scores)