import sqlite3
conn = sqlite3.connect('database/travel.db')
cur = conn.cursor()

# Create chat_messages table
cur.execute("""
CREATE TABLE IF NOT EXISTS chat_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    context_data TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

# Create trip_plans table
cur.execute("""
CREATE TABLE IF NOT EXISTS trip_plans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    destination_id INTEGER,
    destination_name TEXT NOT NULL,
    trip_title TEXT NOT NULL,
    duration INTEGER NOT NULL,
    budget INTEGER,
    plan_data TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(destination_id) REFERENCES destinations(id)
)
""")

conn.commit()
print("Tables created successfully!")

# Verify tables
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cur.fetchall()]
print("Updated tables:", tables)
conn.close()
