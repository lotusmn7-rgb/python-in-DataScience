data = ["25", "30", "40", "abc", "50"]

numbers = []

for value in data:
    try:
        numbers.append(float(value))
    except ValueError:
        print("Invalid Data:", value)

print("Clean Data:", numbers)
print("Average:", sum(numbers) / len(numbers))