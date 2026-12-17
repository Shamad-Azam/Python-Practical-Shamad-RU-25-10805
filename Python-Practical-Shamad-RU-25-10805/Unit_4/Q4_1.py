
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 4
# Question No: 4.1

from datetime import datetime
from collections import Counter
import re

logs = [
    "INFO Server started successfully",
    "INFO User login successful",
    "WARNING High memory usage detected",
    "ERROR Database connection failed",
    "INFO Server running normally",
    "INFO User logout successful",
    "WARNING Disk space is getting low",
    "ERROR File not found",
    "INFO Backup completed successfully",
    "INFO New user registered",
    "WARNING Network speed is low",
    "ERROR Server connection lost",
    "INFO System update completed",
    "INFO User login successful",
    "WARNING CPU usage is high",
    "ERROR Database error occurred",
    "INFO Application started",
    "INFO Backup started",
    "WARNING Storage space is low",
    "ERROR Application stopped"
]

with open("Unit_4/server.log", "w") as file:
    for log in logs:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(timestamp + " " + log + "\n")

with open("Unit_4/server.log", "r") as file:
    data = file.read()

lines = data.splitlines()

total_lines = len(lines)
total_words = len(data.split())
total_characters = len(data)

info_count = 0
warning_count = 0
error_count = 0

all_words = []

for line in lines:
    if "INFO" in line:
        info_count += 1
    elif "WARNING" in line:
        warning_count += 1
    elif "ERROR" in line:
        error_count += 1

    words = re.findall(r"[a-zA-Z0-9]+", line.lower())
    all_words.extend(words)

word_count = Counter(all_words)
top_words = word_count.most_common(5)

report = (
    "========== SERVER LOG REPORT ==========\n"
    "Total Lines: " + str(total_lines) + "\n"
    "Total Words: " + str(total_words) + "\n"
    "Total Characters: " + str(total_characters) + "\n"
    "\nSeverity Report\n"
    "INFO: " + str(info_count) + "\n"
    "WARNING: " + str(warning_count) + "\n"
    "ERROR: " + str(error_count) + "\n"
    "\nTop 5 Frequent Words\n"
)

for word, count in top_words:
    report += word + ": " + str(count) + "\n"

report += "\n========== END OF REPORT ==========\n"

with open("Unit_4/report.txt", "w") as file:
    file.write(report)

with open("Unit_4/audit.txt", "a") as file:
    file.write("Program executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved successfully in report.txt")
print("Execution timestamp added to audit.txt")
