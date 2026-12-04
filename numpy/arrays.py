import numpy as np

# 1. One-dimensional array
a = np.array([10, 20, 30, 40])

# 2. Two-dimensional array
b = np.array([[1, 2, 3], [4, 5, 6]])

# 3. Three-dimensional array
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

# Print arrays and shapes
print("1D Array:", a)
print("Shape:", a.shape)

print("\n2D Array:", b)
print("Shape:", b.shape)

print("\n3D Array:", c)
print("Shape:", c.shape)

d = a.reshape(2, 2)
print("\nReshaped 1D Array to 2D:", d)

e = np.arange(10)
print("\nArange Array:", e)

f = np.ones((3, 3))
print("\nOnes Array:", f)

g = np.zeros((3, 3))
print("\nZeros Array:", g)