"""
Task 2: Create a pairplot for the 'iris' dataset, coloring the points by 'species'. Which species is most easily separable? 
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")

sns.pairplot(
    data=df,
    hue="species",
    diag_kind="hist"
)

plt.suptitle("Pairplot - Iris Dataset", y=1.02)

plt.show()