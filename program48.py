"""
    48. Write a program to plot line bar histogram and 
    pie charts using Python. 
"""
import matplotlib.pyplot as plt

names = ["Komal", "Payal", "Varsha", "Riya"]
marks = [80, 90, 70, 85]

# Line Chart
plt.plot(names, marks, marker='o')
plt.title("Line Chart")
plt.show()

# Bar Chart
plt.bar(names, marks)
plt.title("Bar Chart")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Histogram")
plt.show()

# Pie Chart
plt.pie(marks, labels=names, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()
