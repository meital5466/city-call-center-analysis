import pandas as pd
import matplotlib.pyplot as plt

calls = pd.read_csv("city_calls_2025.csv")

calls["date"] = pd.to_datetime(calls["date"])
calls["month"] = calls["date"].dt.month

order = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
counts = calls["month"].value_counts().reindex(order)

print(counts)

counts.plot(kind="bar")
plt.title("Calls by month - 2025")
plt.ylabel("Number of calls")
plt.tight_layout()
plt.savefig("calls_by_month.png")
plt.show()