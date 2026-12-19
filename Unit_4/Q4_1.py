# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 4
# Question Number: 4.1

from datetime import datetime
from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent

logs = [
    ("INFO", "User login successful"),
    ("WARNING", "High memory usage"),
    ("ERROR", "Connection failed"),
    ("INFO", "Server running normally"),
    ("ERROR", "Database connection failed")
]

with open(folder / "server.log", "w") as f:
    for i in range(20):
        level, msg = logs[i % len(logs)]
        f.write(f"2026-12-19 10:{i:02d}:00 {level} {msg}\n")

with open(folder / "server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()
levels = Counter(line.split()[2] for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total Lines: {len(lines)}",
    f"Total Words: {len(words)}",
    f"Total Characters: {len(data)}"
]

for level in ["INFO", "WARNING", "ERROR"]:
    report.append(f"{level}: {levels[level]}")

report.append("Top 5 Frequent Words:")

for word, count in Counter(words).most_common(5):
    report.append(f"{word}: {count}")

with open(folder / "report.txt", "w") as f:
    f.write("\n".join(report) + "\n")

with open(folder / "audit.txt", "a") as f:
    f.write(f"{datetime.now()} - Log analysis completed\n")

print("\n".join(report))
print("\nReport and audit files generated successfully.")
