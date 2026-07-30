import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_employees.csv")

print("Employee Dataset")
print(df)

print("\n----- Dataset Summary -----")
print("Total Employees:", len(df))
print("Average Age:", round(df["Age"].mean(), 2))
print("Average Salary:", round(df["Salary"].mean(), 2))
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

print("\nEmployees by Department:")
print(df["Department"].value_counts())