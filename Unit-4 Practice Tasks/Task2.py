"""
Task 2. Square and cube
Write two functions, square(n) and cube(n), that return their result (they must not print). Use them in a loop to print a table for n = 1 to 5.
"""

def square(n):
    return n ** 2

def cube(n):
    return n ** 3

print("Number\tSquare\tCube")
print("------------------------")

for n in range(1, 6):
    print(f"{n}\t{square(n)}\t{cube(n)}")