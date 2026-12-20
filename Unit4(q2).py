
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

data = [
    ["ID", "Name", "Branch", "Score"],
    [1, "Rahul", "CSE", 85],
    [2, "Aman", "IT", 70],
    [3, "Ravi", "CSE", 90],
    [4, "Priya", "IT", 65],
    [5, "Neha", "ECE", 80],
    [6, "Raj", "CSE", 75],
    [7, "Anu", "ECE", 95],
    [8, "Ram", "IT", 60],
    [9, "Karan", "CSE", 88],
    [10, "Riya", "ECE", 78]
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(data)

with open("students.csv") as f:
    records = list(csv.DictReader(f))

scores = [int(r["Score"]) for r in records]
clean = [r for r in records if int(r["Score"]) >= 75]

print("Count:", len(scores))
print("Mean:", mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))

groups = {}
for r in records:
    groups.setdefault(r["Branch"], []).append(int(r["Score"]))

print("Group Count:", {k: len(v) for k, v in groups.items()})

with open("students.json", "w") as f:
    json.dump(clean, f, indent=4)

root = ET.Element("Students")
for r in clean:
    student = ET.SubElement(root, "Student")
    for k, v in r.items():
        ET.SubElement(student, k).text = str(v)

ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="unicode")

html = "<html><head><style>table{border-collapse:collapse}td,th{border:1px solid black;padding:8px}</style></head><body><h2>Student Report</h2><table>"
html += "<tr>" + "".join(f"<th>{k}</th>" for k in clean[0]) + "</tr>"

for r in clean:
    html += "<tr>" + "".join(f"<td>{v}</td>" for v in r.values()) + "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("CSV, JSON, XML and HTML files created!")
