
import mysql.connector

# 1. Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="minhminhminh1",
    database="drainage_monitoring",
    port=3306
)

# 2. Create cursor
cursor = conn.cursor()

# 3. Simulate sensor data
data = (
    "DRAIN_04",
    420.5,
    310.0,
    85,
    "2026-12-13 08:30:00"
)

# 4. Insert data into MySQL
sql = """
INSERT INTO sensor_readings
(device_id, weight_g, volume_ml, battery, recorded_at)
VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(sql, data)

# 5. Save changes
conn.commit()

print("Data inserted successfully!")

# 6. Close connection
cursor.close()
conn.close()
