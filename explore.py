import pandas as pd

calls = pd.read_csv("city_calls_2025.csv")

print(calls.head())
print("Total calls:", len(calls))
print(calls["neighborhood"].value_counts())

