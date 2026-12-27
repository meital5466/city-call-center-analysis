import pandas as pd
import matplotlib.pyplot as plt

calls = pd.read_csv("city_calls_2025.csv")

counts = calls["neighborhood"].value_counts()

counts.plot(kind="bar")
plt.title("Calls by neighborhood - 2025")
plt.ylabel("Number of calls")
plt.tight_layout()
plt.savefig("calls_by_neighborhood.png")
plt.show()