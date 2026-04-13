import mysql.connector
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# ---------------- DB CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1111",
    database="it_incident_db"
)

cursor = conn.cursor()

# ---------------- CONFIG ----------------
NUM_ROWS = 80000

categories = ["Network", "Software", "Hardware", "Security", "Database"]
cat_weights = [35, 30, 15, 10, 10]

severities = ["Low", "Medium", "High", "Critical"]
sev_weights = [10, 50, 30, 10]

technicians = ["Tech_A", "Tech_B", "Tech_C", "Tech_D", "Tech_E"]

sla_map = {
    "Low": 72,
    "Medium": 48,
    "High": 24,
    "Critical": 8
}

start_date = datetime(2024, 1, 1)

# ---------------- INSERT QUERY ----------------
query = """
INSERT INTO incidents (
incident_id, category, severity, technician,
incident_date, resolved_date,
resolution_time_hours, sla_hours,
sla_breached, status, location
) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

data_batch = []

for i in range(1, NUM_ROWS + 1):

    category = random.choices(categories, weights=cat_weights)[0]
    severity = random.choices(severities, weights=sev_weights)[0]
    technician = random.choice(technicians)

    incident_date = start_date + timedelta(days=random.randint(0, 365))

    base_sla = sla_map[severity]
    resolution_time = max(1, int(base_sla * random.uniform(0.7, 1.8)))

    resolved_date = incident_date + timedelta(hours=resolution_time)

    sla_breached = 1 if resolution_time > base_sla else 0

    status = random.choices(
        ["Open", "In Progress", "Resolved", "Closed"],
        weights=[10, 20, 40, 30] if sla_breached == 0 else [20, 30, 30, 20]
    )[0]

    location = fake.city()

    data_batch.append((
        i,
        category,
        severity,
        technician,
        incident_date,
        resolved_date,
        resolution_time,
        base_sla,
        sla_breached,
        status,
        location
    ))

    # Insert in batches for speed
    if i % 1000 == 0:
        cursor.executemany(query, data_batch)
        conn.commit()
        data_batch = []
        print(f"{i} rows inserted...")

# final commit
if data_batch:
    cursor.executemany(query, data_batch)
    conn.commit()

print("✅ 80,000 records inserted successfully!")

cursor.close()
conn.close()