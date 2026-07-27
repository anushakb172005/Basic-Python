import pandas as pd

df = pd.read_csv("students.csv")

print("First 5 Rows")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

print("\nStatistics:")
print(df.describe())