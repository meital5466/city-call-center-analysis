import pandas as pd
import matplotlib.pyplot as plt

calls = pd.read_csv("city_calls_2025.csv")

avg = calls.groupby("neighborhood")["handling_hours"].mean()
avg = avg.sort_values().round(1)

print(avg)

avg.plot(kind="barh")
plt.title("Average handling time by neighborhood")
plt.xlabel("Hours")
plt.tight_layout()
plt.savefig("handling_time.png")
plt.show()