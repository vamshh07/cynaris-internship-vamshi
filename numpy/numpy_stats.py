import numpy as np

data = np.loadtxt("data.csv", delimiter=",")

mean = np.mean(data, axis=0)

std = np.std(data, axis=0)

correlation = np.corrcoef(data, rowvar=False)

print("Dataset:\n", data)

print("Mean:")
print(mean)

print("Standard Deviation:")
print(std)

print("Pearson Correlation Matrix:")
print(correlation)