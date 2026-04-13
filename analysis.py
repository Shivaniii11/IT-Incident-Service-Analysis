# ---------------- IMPORTS ----------------
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

# ---------------- DB CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1111",
    database="it_incident_db"
)

# ---------------- LOAD DATA ----------------
query = "SELECT * FROM incidents"
df = pd.read_sql(query, conn)
conn.close()

# ---------------- COLUMN INFO ----------------
print("\n🔹 COLUMN NAMES:")
print(df.columns)

print("\n🔹 DATA TYPES:")
print(df.dtypes)

# Convert date columns
df['incident_date'] = pd.to_datetime(df['incident_date'])
df['resolved_date'] = pd.to_datetime(df['resolved_date'])

# ---------------- BASIC ANALYSIS ----------------
print("\n🔹 DATA SHAPE:", df.shape)

print("\n🔹 NULL VALUES:")
print(df.isnull().sum())

print("\n🔹 UNIQUE VALUES:")
print(df.nunique())

# ---------------- CATEGORY DISTRIBUTION ----------------
category_counts = df['category'].value_counts()
print("\n🔹 CATEGORY DISTRIBUTION:\n", category_counts)

plt.figure()
category_counts.plot(kind='bar')
plt.title("Incidents by Category")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# ---------------- SEVERITY DISTRIBUTION ----------------
severity_counts = df['severity'].value_counts()
print("\n🔹 SEVERITY DISTRIBUTION:\n", severity_counts)

plt.figure()
severity_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Severity Distribution")
plt.ylabel("")
plt.show()

# ---------------- SLA BREACH ANALYSIS ----------------
sla_counts = df['sla_breached'].value_counts()
print("\n🔹 SLA BREACH:\n", sla_counts)

plt.figure()
sla_counts.plot(kind='bar')
plt.title("SLA Breach Count")
plt.xlabel("Breach (0=No, 1=Yes)")
plt.ylabel("Count")
plt.show()

# ---------------- TECHNICIAN PERFORMANCE ----------------
tech_perf = df.groupby("technician")["resolution_time_hours"].mean().sort_values()
print("\n🔹 TECHNICIAN PERFORMANCE:\n", tech_perf)

plt.figure()
tech_perf.plot(kind='bar')
plt.title("Avg Resolution Time by Technician")
plt.xlabel("Technician")
plt.ylabel("Avg Hours")
plt.xticks(rotation=45)
plt.show()

# ---------------- MONTHLY TREND ----------------
df['month'] = df['incident_date'].dt.month
monthly_trend = df.groupby("month")["incident_id"].count()

print("\n🔹 MONTHLY TREND:\n", monthly_trend)

plt.figure()
monthly_trend.plot(kind='line', marker='o')
plt.title("Monthly Incident Trend")
plt.xlabel("Month")
plt.ylabel("Number of Incidents")
plt.show()

# ---------------- RESOLUTION TIME DISTRIBUTION ----------------
plt.figure()
df['resolution_time_hours'].plot(kind='hist', bins=30)
plt.title("Resolution Time Distribution")
plt.xlabel("Hours")
plt.ylabel("Frequency")
plt.show()

# ---------------- CATEGORY vs SLA BREACH ----------------
cat_sla = pd.crosstab(df['category'], df['sla_breached'])
print("\n🔹 CATEGORY vs SLA BREACH:\n", cat_sla)

cat_sla.plot(kind='bar', stacked=True)
plt.title("Category vs SLA Breach")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# ---------------- SEVERITY vs RESOLUTION TIME ----------------
sev_res = df.groupby("severity")["resolution_time_hours"].mean()
print("\n🔹 SEVERITY vs RESOLUTION TIME:\n", sev_res)

plt.figure()
sev_res.plot(kind='bar')
plt.title("Severity vs Avg Resolution Time")
plt.xlabel("Severity")
plt.ylabel("Hours")
plt.show()

# ---------------- STATUS DISTRIBUTION ----------------
status_counts = df['status'].value_counts()
print("\n🔹 STATUS DISTRIBUTION:\n", status_counts)

plt.figure()
status_counts.plot(kind='bar')
plt.title("Incident Status Distribution")
plt.xlabel("Status")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# ---------------- TOP LOCATIONS ----------------
top_locations = df['location'].value_counts().head(10)
print("\n🔹 TOP LOCATIONS:\n", top_locations)

plt.figure()
top_locations.plot(kind='bar')
plt.title("Top 10 Locations with Most Incidents")
plt.xlabel("Location")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# ---------------- CORRELATION ----------------
print("\n🔹 CORRELATION MATRIX:\n")
print(df.corr(numeric_only=True))

# ---------------- END ----------------
print("\n✅ Analysis Completed Successfully!")