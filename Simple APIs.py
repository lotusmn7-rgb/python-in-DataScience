import numpy as np

marks = np.array([
    [80, 85, 90],
    [75, 70, 85],
    [90, 95, 88]
])

print("Complete Array:")
print(marks)

print("Row-wise Average:")
print(np.mean(marks, axis=1))

print("Column-wise Average:")
print(np.mean(marks, axis=0))

print("Total Marks:")
print(np.sum(marks))