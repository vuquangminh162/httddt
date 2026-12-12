
import mysql.connector #Nạp thư viện kết nối MySQL

# Connect to MySQL
conn = mysql.connector.connect( #Thiết lập kết nối đến database
    host="localhost",
    user="root",
    password="minhminhminh1",
    database="drainage_monitoring",
    port=3306
)

print("Connected to MySQL successfully!")

# Close connection
conn.close()
