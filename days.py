import pandas as pd
import matplotlib.pyplot as plt

calls = pd.read_csv("city_calls_2025.csv")

calls["date"] = pd.to_datetime(calls["date"])
calls["day"] = calls["date"].dt.day_name()

order = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
counts = calls["day"].value_counts().reindex(order)

print(counts)

counts.plot(kind="bar")
plt.title("Calls by day of week - 2025")
plt.ylabel("Number of calls")
plt.tight_layout()
plt.savefig("calls_by_day.png")
plt.show()
