import sqlite3
from datetime import date
from agent import generate_report

conn = sqlite3.connect('database/operations.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM daily_operations WHERE date = ?", (str(date.today()),))
data = cursor.fetchone()

conn.close()

if not data:
    print("No data found")
    exit()

raw_data = f"""
Date: {data[0]}
Tickets Received: {data[1]}
Tickets Resolved: {data[2]}
Tickets Pending: {data[3]}
CSAT: {data[9]}%
"""

print("Generating report...\n")

report = generate_report(raw_data)

print(report)

from datetime import date 
filename = f"outputs/report_{date.today()}.txt"
with open(filename, "w") as f:
    f.write(report)