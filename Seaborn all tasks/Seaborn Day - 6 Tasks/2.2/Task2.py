#  Task 2: Create a countplot showing the number of passengers in each 'pclass' on the Titanic. 

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("titanic")

sns.countplot(
    data=df,
    x="pclass"
)

plt.title("Passenger Count by Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")

plt.show()