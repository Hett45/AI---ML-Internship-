"""
Task 1. List basics
Use fruits = ["apple", "banana", "cherry", "date", "fig"]. Predict first, then print: the first and last item, fruits[1:3], the reversed list and the length. Then change the third item to "mango" and print the list. 
"""

fruits = ["apple", "banana", "cherry", "date", "fig"]

print("First Item:", fruits[0])
print("Last Item:", fruits[-1])

print("Sliced List:", fruits[1:3])

print("Reversed List:", fruits[::-1])

print("Length:", len(fruits))

fruits[2] = "mango"

print("\nUpdated List:", fruits)