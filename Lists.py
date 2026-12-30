marks = [75, 85, 90, 65, 80]

# Add new data
marks.append(95)

# Update data
marks[1] = 88

# Filter marks above 80
high_marks = [m for m in marks if m > 80]

print("All Marks:", marks)
print("High Marks:", high_marks)
print("Average:", sum(marks) / len(marks))