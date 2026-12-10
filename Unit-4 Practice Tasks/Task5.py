"""
Task 5. Any number of arguments
Write total(*numbers) that adds up any number of values using a loop (do not use sum()). Test it with no values, one value and five values.
Bonus: write average(*numbers) that returns 0 when no numbers are given.
Hint: inside the function, numbers behaves like a list of everything you passed in.
"""

def total(*numbers):
    result = 0

    for num in numbers:
        result += num

    return result


def average(*numbers):
    if len(numbers) == 0:
        return 0

    return total(*numbers) / len(numbers)


print("Total with no values:", total())
print("Total with one value:", total(10))
print("Total with five values:", total(10, 20, 30, 40, 50))


print("\nAverage with no values:", average())
print("Average with five values:", average(10, 20, 30, 40, 50))