def is_even(n):
    return n % 2 == 0


def is_prime(n):

    if n < 2:
        return False

    if n == 2:
        return True

    if is_even(n):
        return False

    i = 3

    while i * i <= n:
        if n % i == 0:
            return False
        i += 2

    return True


def factorial(n):

    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")

    result = 1

    for i in range(2, n + 1):
        result *= i

    return result