"""
Task 12. Aggregates and axis
Each row of sales is a shop and each column is a month (Jan, Feb, Mar):
sales = np.array([[120, 150, 130],
                  [200, 180, 220],
                  [ 90, 110, 100]])
Print: the grand total, the total per shop, the total per month, the average per month, the index of the best month, the index of the best shop, and the cumulative sum along each row. In words: which axis gives one answer per shop?

"""

import numpy as np

sales = np.array([
    [120, 150, 130],
    [200, 180, 220],
    [90, 110, 100]
])

months = ["Jan", "Feb", "Mar"]

# 1. Grand total
grand_total = np.sum(sales)

# 2. Total per shop (row-wise)
shop_totals = np.sum(sales, axis=1)

# 3. Total per month (column-wise)
month_totals = np.sum(sales, axis=0)

# 4. Average per month
month_averages = np.mean(sales, axis=0)

# 5. Index of the best month
best_month = np.argmax(month_totals)

# 6. Index of the best shop
best_shop = np.argmax(shop_totals)

# 7. Cumulative sum along each row
cumulative_sales = np.cumsum(sales, axis=1)


print("Original Sales Matrix:")
print(sales)

print("\nGrand Total:", grand_total)

print("Total Per Shop:", shop_totals)

print("Total Per Month:", month_totals)

print("Average Per Month:", month_averages)

print("Best Month Index:", best_month)
print("Best Month:", months[best_month])

print("Best Shop Index:", best_shop)

print("\nCumulative Sum Along Each Row:")
print(cumulative_sales)