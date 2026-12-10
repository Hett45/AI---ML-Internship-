"""
Task 13. Recursive thinking
•	(a) Write digit_sum(n) using recursion. digit_sum(4725) should give 18.
•	(b) Write fib(n) using recursion and print the first 10 Fibonacci numbers (0, 1, 1, 2, 3, ...).
•	(c) Bonus: count how many calls fib(20) makes (use a global counter) and explain why this is slow.
Hint: for digit_sum, the last digit is n % 10 and the rest is n // 10.

"""

def digit_sum(n):

    if n < 0:
        raise ValueError("Please enter a non-negative number")

    if n < 10:
        return n

    return (n % 10) + digit_sum(n // 10)


print("Sum of digits of 4725:", digit_sum(4725))