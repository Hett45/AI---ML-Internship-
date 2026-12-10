"""
Task 14. Using modules
Using math and random: print the area of a circle with radius 7 (use math.pi, round to 2 decimals), the hypotenuse of a triangle with sides 3 and 4 (math.sqrt), math.ceil(4.2) and math.floor(4.8), five dice rolls with random.randint(1, 6), and one random pick from ["rock", "paper", "scissors"].
Run the program twice: do the random values change? Then add random.seed(42) at the top and run twice again. What changed? (Remember this: seeds matter again in machine learning.)
"""

import math
import random

radius = 7
area = round(math.pi * radius ** 2, 2)

print("Area of Circle:", area)

hypotenuse = math.sqrt(3 ** 2 + 4 ** 2)

print("Hypotenuse:", hypotenuse)

print("Ceiling of 4.2:", math.ceil(4.2))
print("Floor of 4.8:", math.floor(4.8))

dice_rolls = [random.randint(1, 6) for _ in range(5)]

print("Five Dice Rolls:", dice_rolls)

choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

print("Random Choice:", computer_choice)