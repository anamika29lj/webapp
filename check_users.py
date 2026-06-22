import sqlite3

conn = sqlite3.connect('database/travel.db')
cur = conn.cursor()
cur.execute('SELECT username, email FROM users')
print(cur.fetchall())
conn.close()
