
# ==========================================
# STUDENT PERFORMANCE DATA ANALYSIS
# ==========================================

# 1. Import required libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# 2. Project introduction

print("Student Performance Data Analysis")
print("Project started successfully!")


# 3. Read the CSV file

df = pd.read_csv("students.csv")

print("\nStudent Names and Attendance:")
print(df[["Student", "Attendance"]])


# 4. Display the complete dataset

print("\nComplete Student Dataset:")
print(df)


# 5. Display the first 5 rows

print("\nFirst 5 Rows:")
print(df.head())


# 6. Display the last 5 rows

print("\nLast 5 Rows:")
print(df.tail())


# 7. Display the number of rows and columns

print("\nDataset Shape:")
print(df.shape)


# 8. Display column names

print("\nColumn Names:")
print(df.columns)


# 9. Display information about the dataset

print("\nDataset Information:")
df.info()


# 10. Display statistical summary

print("\nStatistical Summary:")
print(df.describe())


# 11. Calculate correlation between study hours and marks

correlation = df["Study_Hours"].corr(df["Marks"])
print("\nCorrelation:", correlation)


# 12. Calculate average marks

average_marks = df["Marks"].mean()
print("\nAverage Marks:", average_marks)


# 13. Find the highest marks

highest_marks = df["Marks"].max()
print("\nHighest Marks:", highest_marks)


# 14. Find the lowest marks

lowest_marks = df["Marks"].min()
print("\nLowest Marks:", lowest_marks)


# 15. Find students who scored above 75

high_scorers = df[df["Marks"] > 75]

print("\nStudents Scoring Above 75:")
print(high_scorers)


# 16. Find students who scored below 50

low_scorers = df[df["Marks"] < 50]

print("\nStudents Scoring Below 50:")
print(low_scorers)

# 17. Count the total number of students

total_students = len(df)

print("\nTotal Number of Students:", total_students)

# 18. Count students who passed

passed_students = len(df[df["Marks"] >= 50])

print("\nNumber of Students Passed:", passed_students)


# 19. Count students who failed

failed_students = len(df[df["Marks"] < 50])

print("\nNumber of Students Failed:", failed_students)

# 20. Calculate pass percentage

pass_percentage = (passed_students / total_students) * 100

print("\nPass Percentage:", pass_percentage)

# 21. Calculate failure percentage

failure_percentage = (failed_students / total_students) * 100

print("\nFailure Percentage:", failure_percentage)

# 22. Calculate average study hours

average_study_hours = df["Study_Hours"].mean()

print("\nAverage Study Hours:", average_study_hours)

# 23. Find the highest study hours

highest_study_hours = df["Study_Hours"].max()

print("\nHighest Study Hours:", highest_study_hours)

# 24. Find the lowest study hours

lowest_study_hours = df["Study_Hours"].min()

print("\nLowest Study Hours:", lowest_study_hours)

# 25. Find the student with the highest marks

top_student_index = df["Marks"].idxmax()

top_student = df.loc[top_student_index]

print("\nTop Performing Student:")
print(top_student)

# 26. Find the student with the lowest marks

lowest_student_index = df["Marks"].idxmin()

lowest_student = df.loc[lowest_student_index]

print("\nLowest Performing Student:")
print(lowest_student)

# 27. Calculate average attendance

average_attendance = df["Attendance"].mean()

print("\nAverage Attendance:", average_attendance)

# 28. Find the highest attendance

highest_attendance = df["Attendance"].max()

print("\nHighest Attendance:", highest_attendance)

# 29. Find the lowest attendance

lowest_attendance = df["Attendance"].min()

print("\nLowest Attendance:", lowest_attendance)

# 30. Find the student with the highest attendance

highest_attendance_index = df["Attendance"].idxmax()

highest_attendance_student = df.loc[highest_attendance_index]

print("\nStudent with Highest Attendance:")
print(highest_attendance_student)

# 31. Find the student with the lowest attendance

lowest_attendance_index = df["Attendance"].idxmin()

lowest_attendance_student = df.loc[lowest_attendance_index]

print("\nStudent with Lowest Attendance:")
print(lowest_attendance_student)

# 32. Sort students by marks (highest to lowest)

sorted_students = df.sort_values(by="Marks", ascending=False)

print("\nStudents Sorted by Marks (Highest to Lowest):")
print(sorted_students)

# 33. Sort students by marks (lowest to highest)

sorted_students_ascending = df.sort_values(by="Marks", ascending=True)

print("\nStudents Sorted by Marks (Lowest to Highest):")
print(sorted_students_ascending)

# 34. Find students with attendance above 80%

high_attendance = df[df["Attendance"] > 80]

print("\nStudents with Attendance Above 80%:")
print(high_attendance)

# 35. Find students with attendance below 75%

low_attendance = df[df["Attendance"] < 75]

print("\nStudents with Attendance Below 75%:")
print(low_attendance)

# 36. Count students with attendance above 80%

high_attendance_count = df[df["Attendance"] > 80].shape[0]

print("\nNumber of Students with Attendance Above 80%:", high_attendance_count)

# 37. Count students with attendance below 75%

low_attendance_count = df[df["Attendance"] < 75].shape[0]

print("\nNumber of Students with Attendance Below 75%:", low_attendance_count)

# 38. Calculate average marks of students who passed

passed_average = df[df["Marks"] >= 50]["Marks"].mean()

print("\nAverage Marks of Passed Students:", passed_average)

# 39. Calculate average marks of students who failed

failed_average = df[df["Marks"] < 50]["Marks"].mean()

print("\nAverage Marks of Failed Students:", failed_average)

# 40. Find students who scored between 60 and 80

medium_scorers = df[(df["Marks"] >= 60) & (df["Marks"] <= 80)]

print("\nStudents Scoring Between 60 and 80:")
print(medium_scorers)

# 41. Find students who scored below 60

below_60 = df[df["Marks"] < 60]

print("\nStudents Scoring Below 60:")
print(below_60)

# 42. Find students who scored above 80

above_80 = df[df["Marks"] > 80]

print("\nStudents Scoring Above 80:")
print(above_80)

# 43. Find the student with the highest marks and attendance

highest_marks_student = df.loc[df["Marks"].idxmax()]
highest_attendance_student = df.loc[df["Attendance"].idxmax()]

print("\nHighest Marks Student:")
print(highest_marks_student)

print("\nHighest Attendance Student:")
print(highest_attendance_student)

# 44. Calculate the difference between highest and lowest marks

marks_difference = df["Marks"].max() - df["Marks"].min()

print("\nDifference Between Highest and Lowest Marks:", marks_difference)

# 45. Calculate percentage of students who failed

failed_percentage = (failed_students / total_students) * 100

print("\nFailed Students Percentage:", failed_percentage)

# 46. Calculate average attendance of passed students

passed_attendance_average = df[df["Marks"] >= 50]["Attendance"].mean()

print("\nAverage Attendance of Passed Students:", passed_attendance_average)

# 47. Find students who studied more than 4 hours

long_study_students = df[df["Study_Hours"] > 4]

print("\nStudents Who Studied More Than 4 Hours:")
print(long_study_students)

# 48. Calculate average marks of students who studied more than 4 hours

long_study_average = df[df["Study_Hours"] > 4]["Marks"].mean()

print("\nAverage Marks of Students Who Studied More Than 4 Hours:", long_study_average)

# 49. Find students who studied 4 hours or less

short_study_students = df[df["Study_Hours"] <= 4]

print("\nStudents Who Studied 4 Hours or Less:")
print(short_study_students)

# 50. Calculate average marks of students who studied 4 hours or less

short_study_average = df[df["Study_Hours"] <= 4]["Marks"].mean()

print("\nAverage Marks of Students Who Studied 4 Hours or Less:", short_study_average)

# 51. Find the student with the highest study hours

highest_study_index = df["Study_Hours"].idxmax()

highest_study_student = df.loc[highest_study_index]

print("\nStudent with Highest Study Hours:")
print(highest_study_student)

# 52. Find the student with the lowest study hours

lowest_study_index = df["Study_Hours"].idxmin()

lowest_study_student = df.loc[lowest_study_index]

print("\nStudent with Lowest Study Hours:")
print(lowest_study_student)

# 53. Calculate median marks

median_marks = df["Marks"].median()

print("\nMedian Marks:", median_marks)

# 54. Calculate median attendance

median_attendance = df["Attendance"].median()

print("\nMedian Attendance:", median_attendance)

# 55. Count unique attendance values

unique_attendance = df["Attendance"].nunique()

print("\nNumber of Unique Attendance Values:", unique_attendance)

# 56. Display unique attendance values

attendance_values = df["Attendance"].unique()

print("\nUnique Attendance Values:", attendance_values)


# 57. Create a scatter plot

plt.figure(figsize=(8, 5))

plt.scatter(df["Study_Hours"], df["Marks"])

plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid(True)


# 58. Create a bar chart

plt.figure(figsize=(8, 5))

plt.bar(df["Student"], df["Marks"])

plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")


# 59. Display both graphs

plt.show()


# 60. Project completion message

print("\nProject analysis completed successfully!")

