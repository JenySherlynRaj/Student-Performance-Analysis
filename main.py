import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Student Performance Data Analysis")
print("Project started successfully!")


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_csv("students.csv")

# Display the dataset
print(df)


# Display the first 5 rows
print(df.head())

# Display the last 5 rows
print(df.tail())

# Display the number of rows and columns
print(df.shape)

# Display column names
print(df.columns)

# Display information about the dataset
print(df.info())

# Display statistical summary
print(df.describe())

# Calculate correlation between study hours and marks
correlation = df["Study_Hours"].corr(df["Marks"])

print("Correlation:", correlation)

# Create a scatter plot
plt.scatter(df["Study_Hours"], df["Marks"])

# Add title
plt.title("Study Hours vs Marks")

# Add axis labels
plt.xlabel("Study Hours")
plt.ylabel("Marks")

# Add grid lines
plt.grid(True)

# Display graph
plt.show()

# Create a bar chart
plt.bar(df["Student"], df["Marks"])

# Add title
plt.title("Student Marks Comparison")

# Add labels
plt.xlabel("Students")
plt.ylabel("Marks")

# Display graph
plt.show()