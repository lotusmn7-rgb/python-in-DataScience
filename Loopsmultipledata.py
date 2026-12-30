sales = [1200, 1500, 1800, 900, 2000]

total = 0

for amount in sales:
    total += amount

average = total / len(sales)

print("Total Sales:", total)
print("Average Sales:", average)