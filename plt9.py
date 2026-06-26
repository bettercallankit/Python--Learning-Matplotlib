import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data = pd.read_csv("pokemon.csv")
typecount = data["Type 1"].value_counts(ascending = True)
plt.barh(typecount.index, typecount.values)

plt.title ("Count by Pokemon Type:", fontweight= "bold")
plt.xlabel ("Count")
plt.ylabel ("Pokemon Name")

print(typecount)
plt.show()