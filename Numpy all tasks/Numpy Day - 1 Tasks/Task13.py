"""
Task 13. Normalise
Use scores = np.array([45, 62, 78, 90, 55, 71]). (a) Standardise it so that the mean is 0 and the standard deviation is 1: (x - mean) / std. Verify. (b) Scale it to the range 0 to 1: (x - min) / (max - min). Verify. Why will machine learning need this later?

"""

import numpy as np

scores = np.array([45, 62, 78, 90, 55, 71])

# (a) Standardisation (Z-score)

mean = scores.mean()
std = scores.std()

standardised = (scores - mean) / std

print("----- STANDARDISATION -----")
print("Original Scores:", scores)
print("Mean:", mean)
print("Standard Deviation:", std)
print("Standardised Values:", np.round(standardised, 3))

print("\nVerification:")
print("New Mean:", standardised.mean())
print("New Standard Deviation:", standardised.std())

# (b) Min-Max Scaling

minimum = scores.min()
maximum = scores.max()

scaled = (scores - minimum) / (maximum - minimum)

print("\n----- MIN-MAX SCALING -----")
print("Scaled Values:", np.round(scaled, 3))

print("\nVerification:")
print("Minimum:", scaled.min())
print("Maximum:", scaled.max())