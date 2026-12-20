
import csv
import json

data = [
["Rahul",80,75,90,70,85],
["Aman",70,65,75,80,78],
["Ravi",90,85,80,75,82],
["Priya",60,70,65,85,70],
["Neha",85,90,88,65,90],
["Raj",75,80,70,90,75],
["Anu",95,88,95,78,88],
["Ram",65,60,72,88,65],
["Karan",88,78,85,72,80],
["Riya",72,74,68,82,72],
["Amit",81,82,79,69,84],
["Sneha",69,68,73,84,76],
["Vikas",92,91,92,76,93],
["Pooja",77,76,81,91,79],
["Rohit",84,83,86,73,86],
["Simran",58,55,60,87,68],
["Arjun",73,72,77,64,74],
["Kiran",89,87,89,79,89],
["Nisha",67,66,69,86,71],
["Deepak",96,94,93,95,95]
]

subjects = ["Python","Java","Maths","DBMS","English"]

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

students = []
for r in data:
    total = sum(r[1:])
    students.append({
        "Name": r[0],
        "Total": total,
        "Percentage": total/5,
        "Grade": grade(total/5)
    })

avg = [sum(r[i+1] for r in data)/20 for i in range(5)]

print("Subject Averages:")
for s, a in zip(subjects, avg):
    print(s, round(a, 2))

print("\nStudent Report:")
for s in students:
    print(s)

grades = {g: sum(x["Grade"] == g for x in students)
          for g in ["A","B","C","D","F"]}

with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Name"] + subjects + ["Total","Percentage","Grade"])
    for r, s in zip(data, students):
        w.writerow(r + [s["Total"],s["Percentage"],s["Grade"]])

with open("students.json", "w") as f:
    json.dump(students, f, indent=4)

html = """
<html>
<head>
<title>Student Performance</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body style="font-family:Arial;text-align:center">
<h1>Student Performance Report</h1>
<canvas id="bar"></canvas>
<canvas id="pie"></canvas>
<canvas id="hist"></canvas>
"""

html += """
<script>
new Chart(document.getElementById('bar'),{
type:'bar',
data:{labels:""" + json.dumps(subjects) + """,
datasets:[{label:'Average Marks',data:""" + json.dumps(avg) + """}]},
options:{plugins:{title:{display:true,text:'Subject Average'}},
scales:{y:{beginAtZero:true}}}
});

new Chart(document.getElementById('pie'),{
type:'pie',
data:{labels:""" + json.dumps(list(grades.keys())) + """,
datasets:[{data:""" + json.dumps(list(grades.values())) + """,
offset:[20,0,0,0,0]}]},
options:{plugins:{title:{display:true,text:'Grade Distribution'}}}
});

new Chart(document.getElementById('hist'),{
type:'bar',
data:{labels:['50-60','60-70','70-80','80-90','90-100'],
datasets:[{label:'Students',data:""" + json.dumps([
sum(50 <= x["Percentage"] < 60 for x in students),
sum(60 <= x["Percentage"] < 70 for x in students),
sum(70 <= x["Percentage"] < 80 for x in students),
sum(80 <= x["Percentage"] < 90 for x in students),
sum(90 <= x["Percentage"] <= 100 for x in students)
]) + """,backgroundColor:'teal'}]},
options:{plugins:{title:{display:true,text:'Percentage Histogram'}}}
});
</script></body></html>
"""

with open("student_report.html","w") as f:
    f.write(html)

print("\nAll files created successfully!")
