"""
Task 3. np.select
Using the same scores, use np.select to give grades: A for 85 or more, B for 70 or more, C for 55 or more, D for 40 or more, and F below 40. Print the grades, count how many students got a B, and use np.unique(grades, return_counts=True) to count every grade. Experiment: list the conditions from the lowest to the highest. What goes wrong and why?

"""

import numpy as np

scores = np.array([45, 82, 67, 55, 91, 38, 74])

conditions = [
    scores >= 85,
    scores >= 70,
    scores >= 55,
    scores >= 40
]

choices = ["A", "B", "C", "D"]

grades = np.select(conditions, choices, default="F")

b_count = np.sum(grades == "B")

unique_grades, grade_counts = np.unique(
    grades, return_counts=True
)

print("Original Scores:", scores)

print("\nStudent Grades:")
print(grades)

print("\nNumber of B Grades:", b_count)

print("\nGrade Distribution:")

for grade, count in zip(unique_grades, grade_counts):
    print(f"{grade}: {count}")