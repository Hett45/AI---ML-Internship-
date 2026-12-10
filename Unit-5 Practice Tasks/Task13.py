"""
Task 13. enumerate and zip
Use names = ["Riya", "Aarav", "Om", "Mira"] and marks = [88, 72, 95, 60]. Print a numbered list of the names starting from 1. Print each name with its mark using zip. Build a dictionary name: mark using a loop, then again with dict(zip(names, marks)), and check they are equal. Finally print a rank list from the highest mark to the lowest, like "1 Om 95".
"""

names = ["Riya", "Aarav", "Om", "Mira"]
marks = [88, 72, 95, 60]

print("----- NUMBERED STUDENT LIST -----")

for number, name in enumerate(names, start=1):
    print(number, name)

print("\n----- STUDENT MARKS -----")

for name, mark in zip(names, marks):
    print(f"{name}: {mark}")

student_marks = {}

for name, mark in zip(names, marks):
    student_marks[name] = mark

print("\n----- DICTIONARY USING LOOP -----")
print(student_marks)

student_marks_2 = dict(zip(names, marks))

print("\n----- DICTIONARY USING dict(zip()) -----")
print(student_marks_2)


print("\nAre Both Dictionaries Equal?", student_marks == student_marks_2)

ranked_students = sorted(
    zip(names, marks),
    key=lambda student: student[1],
    reverse=True
)

print("\n----- STUDENT RANKING -----")

for rank, (name, mark) in enumerate(ranked_students, start=1):
    print(rank, name, mark)