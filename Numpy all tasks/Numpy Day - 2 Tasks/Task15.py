"""
Task 15. Marks dataset
Run np.random.seed(5) and create marks = np.random.randint(40, 100, (50, 4)): 50 students and 4 subjects (math, science, english, hindi). Save it to marks.csv with the header "math,science,english,hindi" and comments="". Load it back with skiprows=1 and dtype=int. Find: the row number of the topper (highest total) and that student's marks, the average of each subject, and how many students scored below 50 in at least one subject.

"""

import numpy as np

np.random.seed(5)

marks = np.random.randint(40, 100, (50, 4))

subjects = ["math", "science", "english", "hindi"]

# PART 1: Save Dataset to CSV

np.savetxt(
    "marks.csv",
    marks,
    delimiter=",",
    fmt="%d",
    header="math,science,english,hindi",
    comments=""
)

print("Dataset saved successfully!")

# PART 2: Load Dataset

loaded_marks = np.loadtxt(
    "marks.csv",
    delimiter=",",
    skiprows=1,
    dtype=int
)

print("\nLoaded Dataset Shape:", loaded_marks.shape)

# PART 3: Find the Topper

# Calculate total marks of every student
student_totals = loaded_marks.sum(axis=1)

# Find index of the highest total
topper_index = np.argmax(student_totals)

# Get topper's marks
topper_marks = loaded_marks[topper_index]

print("\n----- TOPPER DETAILS -----")
print("Student Number:", topper_index + 1)
print("Row Index:", topper_index)
print("Marks:", topper_marks)
print("Total Marks:", student_totals[topper_index])

# PART 4: Average of Each Subject

subject_averages = loaded_marks.mean(axis=0)

print("\n----- SUBJECT AVERAGES -----")

for subject, average in zip(subjects, subject_averages):
    print(f"{subject.capitalize()}: {average:.2f}")

# PART 5: Students Scoring Below 50

below_50 = np.any(loaded_marks < 50, axis=1)

count = np.sum(below_50)

print("\n----- STUDENTS BELOW 50 -----")
print("Number of Students:", count)