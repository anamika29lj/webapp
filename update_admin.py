import sqlite3
from werkzeug.security import generate_password_hash

# Connect to database
conn = sqlite3.connect('database/travel.db')
cur = conn.cursor()

# Update password for existing anamika user
password_hash = generate_password_hash("anamik@29")
cur.execute("UPDATE users SET password=? WHERE username='anamika'", (password_hash,))
conn.commit()
print("Updated! Username: anamika, Password: anamik@29")

conn.close()
