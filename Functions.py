def analyze_data(data):
    average = sum(data) / len(data)
    highest = max(data)
    lowest = min(data)

    print("Average:", average)
    print("Highest:", highest)
    print("Lowest:", lowest)

marks = [75, 85, 90, 65, 80]

analyze_data(marks)