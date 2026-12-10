import mytools

from mytools import is_prime

import mytools as mt


print("Using import mytools:")
print("Is 10 even?", mytools.is_even(10))


print("\nUsing from mytools import is_prime:")
print("Is 17 prime?", is_prime(17))


print("\nUsing import mytools as mt:")
print("Factorial of 5:", mt.factorial(5))