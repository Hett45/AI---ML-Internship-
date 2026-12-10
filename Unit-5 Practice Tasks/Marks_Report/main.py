students = {}

try:
    with open("marks.txt", "r") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            if len(parts) != 2:
                print(f"Warning: Invalid record on line {line_number}. Skipping.")
                continue

            name = parts[0].strip()
            marks_text = parts[1].strip()

            if not name or not marks_text:
                print(f"Warning: Incomplete record on line {line_number}. Skipping.")
                continue

            try:
                marks = int(marks_text)

            except ValueError:
                print(f"Warning: Invalid marks on line {line_number}. Skipping.")
                continue

            students[name] = marks


except FileNotFoundError:
    print("Error: marks.txt was not found. Please create the file first.")

else:

    if not students:
        print("No valid student records found.")

    else:
        total_marks = sum(students.values())

        average = total_marks / len(students)

        topper = max(students, key=students.get)

        print("\n----- STUDENT ANALYSIS -----")

        print("Number of Students:", len(students))
        print("Average Marks:", round(average, 2))
        print("Topper:", topper)
        print("Topper's Marks:", students[topper])

        with open("report.txt", "w") as report:

            report.write("STUDENT MARKS REPORT\n")
            report.write("--------------------\n\n")

            report.write(f"Number of Students: {len(students)}\n")
            report.write(f"Average Marks: {average:.2f}\n")
            report.write(f"Topper: {topper} ({students[topper]})\n")

            report.write("\nSTUDENT RESULTS:\n")
            report.write("----------------\n")
            for name, marks in students.items():

                if marks >= 40:
                    status = "PASS"
                else:
                    status = "FAIL"

                report.write(f"{name}: {marks} - {status}\n")


        print("\nReport successfully generated: report.txt")