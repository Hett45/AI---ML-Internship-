# Task 3: Create a boxplot showing the 'fare' distribution across different 'pclass' categories. 

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("titanic")

sns.boxplot(
    data=df,
    x="pclass",
    y="fare"
)

plt.title("Fare Distribution Across Passenger Classes")
plt.xlabel("Passenger Class")
plt.ylabel("Ticket Fare")

plt.show()