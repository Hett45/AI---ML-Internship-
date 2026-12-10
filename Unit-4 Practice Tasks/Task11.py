"""
Task 11. Lambda drills
Use these lists:
nums = [3, 8, 15, 22, 7, 10]
names = ["Riya", "Aarav", "Om", "Siddharth", "Mira"]
celsius = [0, 25, 37, 100]
Using lambda with map, filter or sorted: double every number, keep only the even numbers, sort the names by length (shortest first), and convert celsius to Fahrenheit (F = C * 9/5 + 32).
Bonus: sort nums by their last digit.
Hint: wrap map and filter in list(...) to see the result.

"""

nums = [3, 8, 15, 22, 7, 10]
names = ["Riya", "Aarav", "Om", "Siddharth", "Mira"]
celsius = [0, 25, 37, 100]


doubled = list(map(lambda n: n * 2, nums))


even_numbers = list(filter(lambda n: n % 2 == 0, nums))


sorted_names = sorted(names, key=lambda name: len(name))


fahrenheit = list(map(lambda c: c * 9/5 + 32, celsius))


sorted_nums = sorted(nums, key=lambda n: n % 10)


print("Original Numbers:", nums)
print("\nDoubled Numbers:", doubled)
print("Even Numbers:", even_numbers)
print("Names Sorted by Length:", sorted_names)
print("Temperature in Fahrenheit:", fahrenheit)
print("Numbers Sorted by Last Digit:", sorted_nums)