"""
    45.Write a program to perform basic data analysis 
    using Pandas Data Frame.
"""
import pandas as pd

data = {
    "Name": ["Komal", "Payal", "Varsha"],
    "Age": [22, 21, 23],
    "Marks": [80, 90, 85]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("First Records:")
print(df.head())

print("Last Records:")
print(df.tail())

print("Shape:", df.shape)
print("Columns:", df.columns)
print("Maximum Marks:", df["Marks"].max())
print("Minimum Marks:", df["Marks"].min())

print("Description:")
print(df.describe())
