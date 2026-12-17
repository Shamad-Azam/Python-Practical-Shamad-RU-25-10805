
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 4
# Question No: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from html import escape

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "IT", 72, "Pass"],
    [3, "Priya", "CSE", 95, "Pass"],
    [4, "Rohit", "ECE", 45, "Fail"],
    [5, "Neha", "IT", 88, "Pass"],
    [6, "Karan", "CSE", 65, "Pass"],
    [7, "Anjali", "ECE", 78, "Pass"],
    [8, "Vikas", "IT", 35, "Fail"],
    [9, "Sneha", "CSE", 92, "Pass"],
    [10, "Arjun", "ECE", 55, "Fail"]
]

with open("Unit_4/students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

students = []

with open("Unit_4/students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        students.append(row)

scores = [student["Score"] for student in students]

print("========== DATA SUMMARY ==========")
print("Total Records:", len(students))
print("Mean Score:", round(sum(scores) / len(scores), 2))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

print("\n========== BRANCH-WISE SUMMARY ==========")

branches = set(student["Branch"] for student in students)

for branch in sorted(branches):
    branch_scores = [
        student["Score"]
        for student in students
        if student["Branch"] == branch
    ]

    print("\nBranch:", branch)
    print("Count:", len(branch_scores))
    print("Mean:", round(sum(branch_scores) / len(branch_scores), 2))
    print("Minimum:", min(branch_scores))
    print("Maximum:", max(branch_scores))

# Filtering records with score 60 or above
cleaned_students = [
    student for student in students
    if student["Score"] >= 60
]

# Exporting data to JSON
with open("Unit_4/students.json", "w") as file:
    json.dump(cleaned_students, file, indent=4)

# Exporting data to XML
root = ET.Element("Students")

for student in cleaned_students:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("Unit_4/students.xml", encoding="utf-8", xml_declaration=True)

# Creating HTML report
html = """
<html>
<head>
<title>Student Report</title>
<style>
body {
    font-family: Arial;
    margin: 30px;
    background-color: #f2f2f2;
}
table {
    border-collapse: collapse;
    width: 100%;
    background-color: white;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
th {
    background-color: #333333;
    color: white;
}
h2 {
    text-align: center;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in cleaned_students:
    html += "<tr>"
    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html += "<td>" + escape(str(student[key])) + "</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("Unit_4/students.html", "w") as file:
    file.write(html)

print("\nRecords before filtering:", len(students))
print("Records after filtering:", len(cleaned_students))

print("\nFiles Generated Successfully:")
print("students.csv")
print("students.json")
print("students.xml")
print("students.html")
