"""
    47.Write a program to handle missing data using 
    dropna and fill na methods.
"""
import pandas as pd

data = {
    "Name": ["Komal", "Payal", "Varsha"],
    "Marks": [80, None, 90],
    "Age": [22, 21, None]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove missing values
print("After dropna():")
print(df.dropna())

# Fill missing values
print("After fillna():")
print(df.fillna(0))
