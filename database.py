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
connection.commit()
cursor.execute("INSERT INTO applicants (name, phone, resume) VALUES (?, ?, ?)", ("Hamid", "09120000000", "Hamid.pdf"))
connection.commit()