"""
Task 10. Fit a line by hand (machine learning preview)
You have x = np.array([1., 2., 3., 4., 5.]) and y = np.array([2.1, 3.9, 6.2, 7.8, 10.1]). You want a line y = intercept + slope * x.
•	Build X = np.column_stack((np.ones(5), x)). The column of ones is for the intercept.
•	Solve (X.T @ X) w = X.T @ y with np.linalg.solve to get w = [intercept, slope].
•	Predict y for x = 6.
•	Compute the predictions X @ w, the errors y - predictions, and the sum of the squared errors.
•	Compare with np.polyfit(x, y, 1). (Careful: polyfit returns the slope first.)

"""

import numpy as np

x = np.array([1., 2., 3., 4., 5.])
y = np.array([2.1, 3.9, 6.2, 7.8, 10.1])

# PART 1: Build the Design Matrix

X = np.column_stack((np.ones(5), x))

print("Design Matrix:")
print(X)

# PART 2: Calculate Intercept and Slope

w = np.linalg.solve(X.T @ X, X.T @ y)

intercept = w[0]
slope = w[1]

print("\nIntercept:", intercept)
print("Slope:", slope)

# PART 3: Predict y for x = 6

new_x = 6

prediction = intercept + slope * new_x

print("\nPrediction for x = 6:", prediction)

# PART 4: Calculate Predictions and Errors

predictions = X @ w

errors = y - predictions

squared_errors = errors ** 2

sum_squared_errors = np.sum(squared_errors)

print("\nPredictions:")
print(np.round(predictions, 3))

print("\nErrors:")
print(np.round(errors, 3))

print("\nSum of Squared Errors:", round(sum_squared_errors, 6))

# PART 5: Compare with np.polyfit()

polyfit_result = np.polyfit(x, y, 1)

print("\n----- POLYFIT COMPARISON -----")

print("np.polyfit Result:", polyfit_result)

print("Polyfit Slope:", polyfit_result[0])
print("Polyfit Intercept:", polyfit_result[1])