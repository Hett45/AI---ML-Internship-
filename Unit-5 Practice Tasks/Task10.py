"""
Task 10. Marks book
Use marks_book = {"Riya": [88, 92, 79], "Aarav": [65, 70, 58], "Om": [90, 85, 95]}. Calculate each student's average (rounded to 2 decimals) and store them in a new dictionary. Find the topper. Then add a new student Mira with [77, 80, 91], add the mark 72 to Aarav's list, and print who has an average of 75 or above.
"""

marks_book = {
    "Riya": [88, 92, 79],
    "Aarav": [65, 70, 58],
    "Om": [90, 85, 95]
}

averages = {}

for student, marks in marks_book.items():
    averages[student] = round(sum(marks) / len(marks), 2)

print("----- STUDENT AVERAGES -----")
print(averages)

topper = max(averages, key=averages.get)

print("\nTopper:", topper)
print("Topper's Average:", averages[topper])

marks_book["Mira"] = [77, 80, 91]


marks_book["Aarav"].append(72)

print("\n----- UPDATED MARKS BOOK -----")
print(marks_book)

averages = {}

for student, marks in marks_book.items():
    averages[student] = round(sum(marks) / len(marks), 2)

print("\n----- UPDATED STUDENT AVERAGES -----")
print(averages)


qualified_students = [
    student for student, avg in averages.items()
    if avg >= 75
]

print("\nStudents with Average >= 75:")
print(qualified_students)