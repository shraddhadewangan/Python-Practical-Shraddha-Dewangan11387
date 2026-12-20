
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 4
# Question No: 4.2

import csv
import json
import xml.etree.ElementTree as ET
import os
from collections import defaultdict

os.makedirs("Unit_4", exist_ok=True)

csv_file = "Unit_4/students.csv"

# Create sample CSV file
students = [
    [101, "Amit", "CSE", 85, "Pass"],
    [102, "Priya", "IT", 92, "Pass"],
    [103, "Rahul", "CSE", 65, "Pass"],
    [104, "Neha", "ECE", 78, "Pass"],
    [105, "Rohan", "IT", 45, "Fail"],
    [106, "Anjali", "CSE", 88, "Pass"],
    [107, "Karan", "ECE", 55, "Pass"],
    [108, "Sneha", "IT", 95, "Pass"],
    [109, "Vikas", "CSE", 35, "Fail"],
    [110, "Pooja", "ECE", 81, "Pass"],
    [111, "Arjun", "IT", 72, "Pass"],
    [112, "Meena", "CSE", 90, "Pass"]
]

with open(csv_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# Read CSV
records = []

with open(csv_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        records.append(row)

# Filter records
threshold = 60

filtered = [
    row for row in records
    if row["Score"] >= threshold
]

# Group statistics
groups = defaultdict(list)

for row in records:
    groups[row["Branch"]].append(row["Score"])

summary = {}

for branch, scores in groups.items():
    summary[branch] = {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count": len(scores)
    }

print("===== STUDENT DATA SUMMARY =====")

for branch, data in summary.items():
    print(branch, data)

print("\nStudents meeting threshold:", len(filtered))

# Export JSON
with open("Unit_4/students.json", "w") as file:
    json.dump({
        "summary": summary,
        "filtered_students": filtered
    }, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("Unit_4/students.xml", encoding="utf-8",
           xml_declaration=True)

# Export HTML
html = """
<html>
<head>
<title>Student Report</title>
<style>
body {font-family: Arial; margin: 30px;}
table {border-collapse: collapse; width: 100%;}
th, td {border: 1px solid black; padding: 10px;}
th {background-color: lightblue;}
h2 {color: darkblue;}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th><th>Name</th><th>Branch</th>
<th>Score</th><th>Status</th>
</tr>
"""

for student in filtered:
    html += "<tr>"
    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html += f"<td>{student[key]}</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("Unit_4/students.html", "w") as file:
    file.write(html)

print("\nCSV, JSON, XML and HTML files created successfully!")
