import sqlite3
from werkzeug.security import generate_password_hash

# Connect to database
conn = sqlite3.connect('database/travel.db')
cur = conn.cursor()

# Check if admin already exists
cur.execute("SELECT * FROM users WHERE username='anamika'")
admin = cur.fetchone()

if admin:
    print("Admin user already exists!")
else:
    # Create admin user
    password_hash = generate_password_hash("anamika@29")
    cur.execute("INSERT INTO users (username, email, password, is_verified) VALUES (?, ?, ?, 1)",
               ("anamika", "anamika@travelai.com", password_hash))
    conn.commit()
    print("Admin user created!")
    print("Username: anamika")
    print("Password: anamika@29")

conn.close()
