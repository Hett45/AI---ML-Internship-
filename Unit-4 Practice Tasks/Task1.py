"""
Task 1. Built-in toolkit
A teacher has the marks marks = [72, 45, 88, 60, 91]. Using only built-in functions (no loops), print: how many marks there are, the total, the highest, the lowest, the marks in ascending order, the marks in descending order, and the average rounded to 2 decimals. Then print the original list again. Did sorted() change it?
Hint: sorted() has an option called reverse=True.
"""

marks = [72, 45, 88, 60, 91]

total_marks = sum(marks)
highest = max(marks)
lowest = min(marks)
ascending = sorted(marks)
descending = sorted(marks, reverse=True)
average = round(total_marks / len(marks), 2)

print("Original Marks:", marks)
print("Number of Marks:", len(marks))
print("Total Marks:", total_marks)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Ascending Order:", ascending)
print("Descending Order:", descending)
print("Average Marks:", average)

print("\nOriginal List After Sorting:", marks)