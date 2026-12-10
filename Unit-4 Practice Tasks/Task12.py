"""
Task 12. Recursion warm-up
•	(a) Write factorial(n) with recursion and test factorial(5). Then try factorial(0) with the base case n == 1. What happens? Fix it.
•	(b) Write countdown(n) that prints n, n-1, ... 1 and then "Liftoff!", using recursion (no loop).
"""

def countdown(n):

    if n <= 0:
        print("Liftoff!")
        return

    print(n)

    countdown(n - 1)


countdown(5)