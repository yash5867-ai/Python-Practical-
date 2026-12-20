
from collections import Counter
from datetime import datetime

logs = [
    "2026-12-19 INFO Server started successfully",
    "2026-12-19 INFO User logged in",
    "2026-12-19 WARNING High memory usage",
    "2026-12-19 ERROR Database connection failed",
    "2026-12-19 INFO Request received",
    "2026-12-19 INFO File uploaded",
    "2026-12-19 WARNING Slow response detected",
    "2026-12-19 ERROR File not found",
    "2026-12-19 INFO User logged out",
    "2026-12-19 INFO Server running",
    "2026-12-19 ERROR Network failure",
    "2026-12-19 INFO Backup completed",
    "2026-12-19 WARNING Low disk space",
    "2026-12-19 INFO New request received",
    "2026-12-19 ERROR Login failed",
    "2026-12-19 INFO Server started",
    "2026-12-19 WARNING CPU usage high",
    "2026-12-19 INFO Data saved",
    "2026-12-19 ERROR Access denied",
    "2026-12-19 INFO Server stopped"
]

with open("server.log", "w") as f:
    f.write("\n".join(logs))

with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()
count = Counter(data.lower().split())

report = f"""LOG ANALYSIS REPORT
Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {len(data)}
INFO: {data.count('INFO')}
WARNING: {data.count('WARNING')}
ERROR: {data.count('ERROR')}

Top 5 Words:
{count.most_common(5)}
"""

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write("Executed: " + str(datetime.now()) + "\n")

print(report)
print("Files created successfully!")
