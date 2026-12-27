import pandas as pd
import matplotlib.pyplot as plt

calls = pd.read_csv("city_calls_2025.csv")

calls["date"] = pd.to_datetime(calls["date"])
calls["month"] = calls["date"].dt.month

Noise = calls[calls["category"] == "Noise"]
counts = Noise["month"].value_counts().sort_index()

print(counts)

counts.plot(kind="bar")
plt.title("Noise calls by month - 2025")
plt.ylabel("Number of calls")
plt.tight_layout()
plt.savefig("noise_by_month.png")
plt.show()