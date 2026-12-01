"""
    46.Write a program to create a Data Frame from 
    CSV or Excel files.
"""
import pandas as pd

# Create DataFrame
data = {
    "Name": ["Komal", "Payal", "Varsha"],
    "Marks": [80, 90, 85]
}

df = pd.DataFrame(data)

# Save CSV file
df.to_csv("student.csv", index=False)

# Read CSV file
data1 = pd.read_csv("student.csv")
print("CSV Data:")
print(data1)

# Save Excel file
df.to_excel("student.xlsx", index=False)

# Read Excel file
data2 = pd.read_excel("student.xlsx")
print("Excel Data:")
print(data2)
