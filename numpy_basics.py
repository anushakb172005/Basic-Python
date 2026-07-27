# import numpy as np
# arr1 = np.array([10, 20, 30, 40, 50])
# arr2 = np.array([[1, 2, 3],
#                  [4, 5, 6]])

# print("1D Array:")
# print(arr1)

# print("\n2D Array:")
# print(arr2)
# print("Shape:", arr2.shape)
# print("Size:", arr2.size)
# print("Data Type:", arr2.dtype)

#Mathematical Operations
# import numpy as np

# a = np.array([10, 20, 30])

# b = np.array([1, 2, 3])

# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)


#Array calculations
# import numpy as np

# numbers = np.array([5, 10, 15, 20, 25])

# print("Sum:", np.sum(numbers))
# print("Mean:", np.mean(numbers))
# print("Maximum:", np.max(numbers))
# print("Minimum:", np.min(numbers))
# print("Standard Deviation:", np.std(numbers))


#Array Indexing and slicing
# import numpy as np

# arr = np.array([10, 20, 30, 40, 50])

# print(arr[0])
# print(arr[2])

# print(arr[1:4])
# print(arr[:3])
# print(arr[3:])


#Reshape Arrays
# import numpy as np
# arr = np.array([1,2,3,4,5,6])
# new_arr = arr.reshape(2,3)
# print(new_arr)

#Special Arrays
import numpy as np
print(np.zeros((2,3)))
print(np.ones((3,2)))
print(np.arange(1,11))
print(np.linspace(0,100,5))