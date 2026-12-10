"""
Task 15. Write, read, append
Write these 5 names to names.txt, one per line: Riya, Aarav, Om, Mira, Kabir. Read the file back and print each line with a line number. Append two more names (Diya, Tara) and print how many lines the file has now.
Last step: open the file with mode "w" and write one name. Read it back. What happened to the old names?
"""

names = ["Riya", "Aarav", "Om", "Mira", "Kabir"]

with open("names.txt", "w") as file:

    for name in names:
        file.write(name + "\n")

print("----- INITIAL FILE CONTENTS -----")

with open("names.txt", "r") as file:

    for line_number, line in enumerate(file, start=1):
        print(f"{line_number}. {line.strip()}")

with open("names.txt", "a") as file:

    file.write("Diya\n")
    file.write("Tara\n")


with open("names.txt", "r") as file:

    line_count = sum(1 for line in file)

print("\nTotal Lines After Appending:", line_count)

with open("names.txt", "w") as file:

    file.write("Neha\n")

print("\n----- FILE AFTER OVERWRITING -----")

with open("names.txt", "r") as file:

    for line in file:
        print(line.strip())