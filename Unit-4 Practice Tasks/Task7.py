"""
Task 7. Many values back
Write stats(numbers) that returns the smallest, the largest and the average of a list. Unpack the result into three variables and print them. Test with [72, 45, 88, 60, 91] and with a list that has only one number. What type of object does stats return?
"""

def stats(numbers):
    smallest = min(numbers)
    largest = max(numbers)
    average = sum(numbers) / len(numbers)

    return smallest, largest, average


marks = [72, 45, 88, 60, 91]

smallest, largest, avg = stats(marks)

print("List:", marks)
print("Smallest:", smallest)
print("Largest:", largest)
print("Average:", avg)


single_number = [50]

smallest, largest, avg = stats(single_number)

print("\nSingle Number List:", single_number)
print("Smallest:", smallest)
print("Largest:", largest)
print("Average:", avg)