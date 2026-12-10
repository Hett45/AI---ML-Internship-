"""
Task 1. List vs array
A shop has prices = [120, 250, 80, 400, 150].
•	(a) Print prices * 2.
•	(b) Convert prices to a NumPy array and print array * 2.
•	(c) Add 18% GST to every price and round to 2 decimals. One line, no loop.
•	(d) In one sentence: why are the results of (a) and (b) different?
"""

import numpy as np

prices = [120, 250, 80, 400, 150]

print("----- PYTHON LIST -----")
print("Prices * 2:", prices * 2)


price_array = np.array(prices)

print("\n----- NUMPY ARRAY -----")
print("Array:", price_array)
print("Array * 2:", price_array * 2)


gst_prices = np.round(price_array * 1.18, 2)

print("\n----- GST CALCULATION -----")
print("Prices After 18% GST:", gst_prices)