
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 5
# Question No: 5.2

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Name": [
        "Aman", "Rahul", "Priya", "Rohit", "Sneha",
        "Vikas", "Anjali", "Karan", "Neha", "Arjun",
        "Pooja", "Amit", "Riya", "Sahil", "Kavya",
        "Manish", "Simran", "Varun", "Isha", "Aditya"
    ],
    "Python": [85, 72, 91, 65, 88, 76, 95, 69, 82, 74, 90, 68, 86, 79, 93, 71, 84, 89, 77, 96],
    "Java": [80, 75, 89, 70, 92, 81, 94, 67, 85, 78, 88, 72, 90, 83, 95, 69, 86, 91, 74, 97],
    "Maths": [78, 68, 85, 62, 90, 73, 92, 65, 80, 71, 87, 66, 84, 76, 91, 70, 82, 88, 75, 94],
    "DBMS": [88, 74, 92, 68, 85, 79, 96, 71, 83, 76, 89, 70, 87, 80, 94, 73, 85, 90, 78, 98],
    "Computer_Network": [82, 70, 88, 64, 91, 77, 93, 68, 86, 73, 85, 69, 89, 81, 92, 72, 87, 90, 76, 95]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "DBMS", "Computer_Network"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("STUDENT PERFORMANCE DATA")
print(df)

print("\nSUBJECT-WISE AVERAGE MARKS")
print(df[subjects].mean())

print("\nSTUDENT TOTAL AND PERCENTAGE")
print(df[["Name", "Total", "Percentage", "Grade"]])

print("\nGRADE DISTRIBUTION")
grade_counts = df["Grade"].value_counts().sort_index()
print(grade_counts)

print("\nCLASS AVERAGE PERCENTAGE")
print(df["Percentage"].mean())

print("\nTOPPER")
print(df.loc[df["Percentage"].idxmax()])

# Grouped Bar Chart

top_students = df.head(5)

x = np.arange(len(top_students))
width = 0.15

plt.figure(figsize=(12, 7))

for i, subject in enumerate(subjects):
    plt.bar(
        x + i * width,
        top_students[subject],
        width,
        label=subject
    )

plt.xticks(x + width * 2, top_students["Name"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Subject-wise Marks of First Five Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

for container in plt.gca().containers:
    plt.bar_label(container, fontsize=7)

plt.tight_layout()
plt.savefig("Unit_5/grouped_bar_chart.png", dpi=300)
plt.show()

# Grade Distribution Pie Chart

explode = [0.1 if count == grade_counts.max() else 0
           for count in grade_counts]

plt.figure(figsize=(8, 8))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("Unit_5/grade_pie_chart.png", dpi=300)
plt.show()

# Percentage Histogram

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Students"
)

plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.title("Distribution of Student Percentages")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("Unit_5/percentage_histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully in Unit_5 folder.")
