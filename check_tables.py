import sqlite3
conn = sqlite3.connect('database/travel.db')
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cur.fetchall()]
print("Tables in database:", tables)
conn.close()
