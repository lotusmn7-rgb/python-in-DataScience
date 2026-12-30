import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita"],
    "Marks": [75, 95, 65, 88]
}

df = pd.DataFrame(data)

# Filter students with marks above 80
filtered = df[df["Marks"] > 80]

# Sort by marks
sorted_data = df.sort_values(
    by="Marks",
    ascending=False
)

print("Filtered Data:")
print(filtered)

print("\nSorted Data:")
print(sorted_data)