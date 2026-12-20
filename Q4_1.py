
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 4
# Question No: 4.1

from collections import Counter
from datetime import datetime

# Generate sample server log
sample_logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:05:00 INFO User login successful",
    "2026-12-20 09:10:00 WARNING High memory usage detected",
    "2026-12-20 09:15:00 ERROR Database connection failed",
    "2026-12-20 09:20:00 INFO Database connection restored",
    "2026-12-20 09:25:00 INFO User logout successful",
    "2026-12-20 09:30:00 WARNING Disk space running low",
    "2026-12-20 09:35:00 INFO Backup started",
    "2026-12-20 09:40:00 ERROR Backup process failed",
    "2026-12-20 09:45:00 INFO Backup restarted",
    "2026-12-20 09:50:00 INFO Backup completed",
    "2026-12-20 09:55:00 WARNING CPU usage high",
    "2026-12-20 10:00:00 INFO Server running normally",
    "2026-12-20 10:05:00 ERROR Network timeout",
    "2026-12-20 10:10:00 INFO Network restored",
    "2026-12-20 10:15:00 INFO User login successful",
    "2026-12-20 10:20:00 WARNING Slow response detected",
    "2026-12-20 10:25:00 INFO System check completed",
    "2026-12-20 10:30:00 ERROR Authentication failed",
    "2026-12-20 10:35:00 INFO Server shutdown"
]

# Write mode
with open("Unit_4/server.log", "w") as file:
    file.write("\n".join(sample_logs))

# Read mode
with open("Unit_4/server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
characters = len(content)

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

word_counter = Counter(
    word.lower().strip(".,:!?()[]")
    for word in words
)

top_words = word_counter.most_common(5)

report = f"""
========== SERVER LOG REPORT ==========

Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {characters}

Severity Analysis:
INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

report += "\nReport Generated: " + str(datetime.now())

# Write report
with open("Unit_4/report.txt", "w") as file:
    file.write(report)

# Append audit log
with open("Unit_4/audit.txt", "a") as file:
    file.write(
        "Executed at: " + str(datetime.now()) + "\n"
    )

print(report)
print("\nFiles generated successfully!")
