"""
 Task 2: Use .iloc to extract the bottom-right 5×3 sub-matrix of the Titanic DataFrame. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

result = df.iloc[-5:, -3:]

print("Bottom-Right 5×3 Sub-Matrix:")
print(result)

print("\nShape:", result.shape)