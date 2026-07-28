import pandas as pd

# Load dataset
df = pd.read_csv("employees1.csv")

print("Original Dataset:")
print(df)

# ----------------------------
# Select Specific Columns
# ----------------------------
print("\nName and Salary Columns:")
print(df[["Name", "Salary"]])

# ----------------------------
# Filter Rows
# ----------------------------
print("\nEmployees with Salary greater than 60000:")
filtered_salary = df[df["Salary"] > 60000]
print(filtered_salary)

print("\nEmployees from IT Department:")
filtered_department = df[df["Department"] == "IT"]
print(filtered_department)

print("\nEmployees older than 30:")
filtered_age = df[df["Age"] > 30]
print(filtered_age)

# ----------------------------
# Sort Dataset
# ----------------------------
print("\nSorted by Salary (Ascending):")
print(df.sort_values(by="Salary"))

print("\nSorted by Age (Descending):")
print(df.sort_values(by="Age", ascending=False))

# ----------------------------
# Save Filtered Dataset
# ----------------------------
filtered_salary.to_csv("filtered_employees.csv", index=False)

print("\nFiltered dataset saved as 'filtered_employees.csv'")