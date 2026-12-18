import sqlite3

connection = sqlite3.connect("jobs.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS applicants (
    id INTEGER PRIMARY KEY,
    name TEXT,
    phone TEXT,
    resume TEXT
)
""")

cursor.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS unique_phone
ON applicants(phone)
""")

connection.commit()
connection.close()

print("Database initialized successfully!")