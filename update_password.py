import sqlite3
from werkzeug.security import generate_password_hash

# Create new password hash
new_password = "anamik@29"
password_hash = generate_password_hash(new_password)

# Update the password in database
conn = sqlite3.connect('database/travel.db')
cur = conn.cursor()
cur.execute('UPDATE users SET password = ? WHERE username = ?', (password_hash, 'anamika'))
conn.commit()
print(f"Password updated for anamika!")
print(f"New hash: {password_hash}")
conn.close()
