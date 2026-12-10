"""
Task 14. Comprehension makeover
For each item, first write it with a normal loop, then as a one-line comprehension, and check that both give the same result with ==:
•	(a) the squares of 1 to 10
•	(b) the even numbers from 1 to 20
•	(c) the upper-case version of every name longer than 3 letters from names above
•	(d) a dictionary mapping each number from 1 to 5 to its cube
Bonus: flatten matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] into one list of 9 numbers using a comprehension with two for parts.

"""

squares_loop = []

for n in range(1, 11):
    squares_loop.append(n ** 2)

squares_comp = [n ** 2 for n in range(1, 11)]

print("----- SQUARES -----")
print("Using Loop:", squares_loop)
print("Using Comprehension:", squares_comp)
print("Both Equal:", squares_loop == squares_comp)

evens_loop = []

for n in range(1, 21):
    if n % 2 == 0:
        evens_loop.append(n)

evens_comp = [n for n in range(1, 21) if n % 2 == 0]

print("\n----- EVEN NUMBERS -----")
print("Using Loop:", evens_loop)
print("Using Comprehension:", evens_comp)
print("Both Equal:", evens_loop == evens_comp)

names = ["Riya", "Aarav", "Om", "Mira"]

names_loop = []

for name in names:
    if len(name) > 3:
        names_loop.append(name.upper())

names_comp = [name.upper() for name in names if len(name) > 3]

print("\n----- UPPERCASE NAMES -----")
print("Using Loop:", names_loop)
print("Using Comprehension:", names_comp)
print("Both Equal:", names_loop == names_comp)

cubes_loop = {}

for n in range(1, 6):
    cubes_loop[n] = n ** 3

cubes_comp = {n: n ** 3 for n in range(1, 6)}

print("\n----- DICTIONARY OF CUBES -----")
print("Using Loop:", cubes_loop)
print("Using Comprehension:", cubes_comp)
print("Both Equal:", cubes_loop == cubes_comp)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flat_loop = []

for row in matrix:
    for num in row:
        flat_loop.append(num)

flat_comp = [num for row in matrix for num in row]

print("\n----- MATRIX FLATTENING -----")
print("Using Loop:", flat_loop)
print("Using Comprehension:", flat_comp)
print("Both Equal:", flat_loop == flat_comp)