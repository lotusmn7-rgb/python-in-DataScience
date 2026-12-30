import json

data = {
    "name": "Ram",
    "age": 20,
    "marks": [85, 90, 95]
}

# Convert dictionary to JSON
json_data = json.dumps(data, indent=4)

print("JSON Data:")
print(json_data)

# Convert JSON back to dictionary
new_data = json.loads(json_data)

print("Student Name:", new_data["name"])
print("Marks:", new_data["marks"])