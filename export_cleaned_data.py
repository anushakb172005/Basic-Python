import pandas as pd

# Load dataset
df = pd.read_csv("employees2.csv")

print("Original Dataset:")
print(df)

# -------------------------
# Handle Missing Values
# -------------------------
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# -------------------------
# Remove Duplicate Records
# -------------------------
df = df.drop_duplicates()

# -------------------------
# Correct Data Types
# -------------------------
df["Age"] = df["Age"].astype(int)
df["Salary"] = df["Salary"].astype(int)

print("\nCleaned Dataset:")
print(df)

# -------------------------
# Export Cleaned Dataset
# -------------------------
df.to_csv("cleaned_employees.csv", index=False)

print("\n✅ Cleaned dataset has been saved as 'cleaned_employees.csv'")

df.to_csv("cleaned_employees.csv", index=False)