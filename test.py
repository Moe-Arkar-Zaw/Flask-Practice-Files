import pandas as pd

# Create data
data = {
    "Name": ["John Doe", "Jane Smith", "Mike Brown", "Sarah Lee", "Alex Wong"],
    "Age": [28, 34, 22, 45, 31]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to Excel file (XLSX format)
df.to_excel("people_ages.xlsx", index=False, engine="openpyxl")

print("File saved as 'people_ages.xlsx'")
