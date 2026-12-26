import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("titanic.csv")
print(len(df))
print(df["Age"].mean())
df["Age"].plot.hist()
plt.title("Age of Passengers")
plt.xlabel("Age")
plt.savefig("age_hist.png")