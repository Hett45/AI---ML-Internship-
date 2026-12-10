"""
Task 13. Sort a table
Each row of table is (student id, marks): table = np.array([[3, 72], [1, 45], [2, 88], [4, 60]]). (a) Sort the rows by marks from highest to lowest. (b) Print np.sort(table, axis=1). What did it do to the data? (c) Print np.sort(table, axis=0). What is wrong with the result? (d) Sort the rows by student id.

"""

import numpy as np

table = np.array([
    [3, 72],
    [1, 45],
    [2, 88],
    [4, 60]
])

print("Original Table:")
print(table)


# (a) Sort rows by marks (highest to lowest)
sorted_by_marks = table[np.argsort(table[:, 1])[::-1]]

print("\n(a) Sorted by Marks (Descending):")
print(sorted_by_marks)


# (b) Sort elements within each row
print("\n(b) np.sort(table, axis=1):")
print(np.sort(table, axis=1))


# (c) Sort each column independently
print("\n(c) np.sort(table, axis=0):")
print(np.sort(table, axis=0))


# (d) Sort rows by student ID
sorted_by_id = table[np.argsort(table[:, 0])]

print("\n(d) Sorted by Student ID:")
print(sorted_by_id)