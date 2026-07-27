import numpy as np

marks = np.array([78, 85, 92, 67, 88, 95, 73, 81])

print("Student Marks:", marks)

print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Total Marks:", np.sum(marks))

print("Students scoring above 80:")
print(marks[marks > 80])