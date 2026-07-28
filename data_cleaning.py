import pandas as pd

# Load dataset
df = pd.read_csv("employees.csv")

print("Original Dataset")
print(df)

# -------------------------
# Check Missing Values
# -------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------
# Fill Missing Values
# -------------------------
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# -------------------------
# Remove Duplicate Rows
# -------------------------
df = df.drop_duplicates()

# -------------------------
# Correct Data Types
# -------------------------
df["Age"] = df["Age"].astype(int)
df["Salary"] = df["Salary"].astype(int)

print("\nCleaned Dataset")
print(df)

print("\nData Types")
print(df.dtypes)

print("\nDataset Info")
print(df.info())