"""
Task 12. Parse a record
A line from a data file looks like this: line = "Riya,21,Surat,88".
•	Split it on commas and build a dictionary with the keys name, age, city and marks. The age and marks must be numbers, not text.
•	Print "Riya from Surat scored 88" using an f-string.
•	Join the original parts back together with " | ".
Then use lines = ["Riya,21,Surat,88", "Aarav,22,Pune,72", "Om,20,Surat,95"]. Build a list of dictionaries, one per line. Print the average marks and the names of students from Surat.

"""

line = "Riya,21,Surat,88"

parts = line.split(",")

student = {
    "name": parts[0],
    "age": int(parts[1]),
    "city": parts[2],
    "marks": int(parts[3])
}

print("Student Dictionary:", student)

print(f"{student['name']} from {student['city']} scored {student['marks']}")

joined_record = " | ".join(parts)

print("Joined Record:", joined_record)

lines = [
    "Riya,21,Surat,88",
    "Aarav,22,Pune,72",
    "Om,20,Surat,95"
]


def parse_record(line):
    parts = line.split(",")

    return {
        "name": parts[0],
        "age": int(parts[1]),
        "city": parts[2],
        "marks": int(parts[3])
    }


students = [parse_record(line) for line in lines]

print("\n----- ALL STUDENT RECORDS -----")

for student in students:
    print(student)


total_marks = sum(student["marks"] for student in students)
average_marks = total_marks / len(students)

print("\nAverage Marks:", average_marks)


surat_students = [
    student["name"]
    for student in students
    if student["city"] == "Surat"
]

print("Students from Surat:", surat_students)