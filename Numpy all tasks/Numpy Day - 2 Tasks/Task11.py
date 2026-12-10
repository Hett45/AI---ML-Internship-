"""
Task 11. Sort and rank
Use names = np.array(["Riya", "Aarav", "Om", "Mira", "Kabir", "Diya"]) and scores = np.array([72, 45, 88, 60, 91, 55]). Print: (a) the scores sorted ascending and the original scores (are they changed?), (b) np.argsort(scores), (c) the names from the highest to the lowest score, (d) the names of the top 3, (e) the rank of each student (1 = best). Hint for (e): applying argsort twice turns an order into ranks. (f) The names of the best and worst student using argmax and argmin.

"""

import numpy as np

names = np.array(["Riya", "Aarav", "Om", "Mira", "Kabir", "Diya"])
scores = np.array([72, 45, 88, 60, 91, 55])


# (a) Sort scores in ascending order
sorted_scores = np.sort(scores)

print("----- SORTING -----")
print("Ascending Scores:", sorted_scores)
print("Original Scores:", scores)


# (b) Get sorted indices
indices = np.argsort(scores)

print("\n----- SORTED INDICES -----")
print("Argsort:", indices)


# (c) Names from highest to lowest score
descending_indices = np.argsort(scores)[::-1]
ranked_names = names[descending_indices]

print("\n----- RANKING -----")
print("Names (Highest to Lowest):", ranked_names)


# (d) Top 3 students
top_three = names[descending_indices[:3]]

print("\nTop 3 Students:", top_three)


# (e) Calculate rank of each student
ranks = np.argsort(descending_indices) + 1

print("\n----- INDIVIDUAL RANKS -----")

for name, score, rank in zip(names, scores, ranks):
    print(f"{name}: Score = {score}, Rank = {rank}")


best_index = np.argmax(scores)
worst_index = np.argmin(scores)

print("\n----- BEST AND WORST STUDENTS -----")

print("Best Student:", names[best_index], "-", scores[best_index])
print("Worst Student:", names[worst_index], "-", scores[worst_index])