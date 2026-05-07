import sqlite3

conn = sqlite3.connect("database/attendance.db")
cursor = conn.cursor()

cursor.execute("UPDATE users SET role='student'")
cursor.execute("UPDATE users SET role='admin', password='anuj123' WHERE username='anuj'")
cursor.execute("UPDATE users SET role='admin',  password='rahul123' WHERE username='rahul'")

conn.commit()
conn.close()

print("✅ Roles fixed successfully")