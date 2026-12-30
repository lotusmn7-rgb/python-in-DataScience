import numpy as np

marks = np.array([75, 85, 90, 65, 80])

print("Array:", marks)
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Standard Deviation:", np.std(marks))

# Add 5 marks to every student
new_marks = marks + 5

print("Updated Marks:", new_marks)