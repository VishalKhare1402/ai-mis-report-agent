import sqlite3, random
from datetime import date, timedelta

conn = sqlite3.connect('database/operations.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS daily_operations (
date TEXT, tickets_received INTEGER, tickets_resolved INTEGER,
tickets_carried_forward INTEGER, avg_resolution_hrs REAL,
target_resolution_hrs REAL, system_downtime_mins INTEGER,
agents_present INTEGER, agents_absent INTEGER,
csat_score REAL, target_csat REAL, top_complaint_category TEXT)''')

categories = ['Billing','Technical','Delivery','Refund','Account']

for i in range(30):
    d = date.today() - timedelta(days=i)
    received = random.randint(800, 1500)
    resolved = random.randint(700, received)

    cursor.execute('INSERT INTO daily_operations VALUES (?,?,?,?,?,3.0,?,?,?,?,85.0,?)',
    (str(d), received, resolved, received-resolved,
    round(random.uniform(2.5,5.0),1), random.randint(0,90),
    random.randint(8,12), random.randint(0,3),
    round(random.uniform(70,92),1), random.choice(categories)))

conn.commit()
conn.close()

print("Database created!")