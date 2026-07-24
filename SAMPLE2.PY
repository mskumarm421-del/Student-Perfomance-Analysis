import pandas as pd
import matplotlib.pyplot as plt
from pandas import read_csv
df = read_csv("student_detail.csv")
print(df)

plt.figure(figsize=(10,5))
plt.plot(df["StudentID"], df["CGPA"])
plt.title("Student CGPA")
plt.xlabel("Student ID")
plt.ylabel("CGPA")

dept = df["Department"].value_counts()
plt.bar(dept.index, dept.values)
plt.title("Students in Each Department")
plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.show()

plt.figure(figsize=(7,7))
plt.pie(dept.values,
        labels=dept.index,
        autopct="%1.1f%%")
plt.title("Students by Department")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["Attendance"], df["CGPA"])
plt.title("Attendance vs CGPA")
plt.xlabel("Attendance")
plt.ylabel("CGPA")
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["CGPA"], bins=10)
plt.title("CGPA Distribution")
plt.xlabel("CGPA")
plt.ylabel("Number of Students")
plt.show()