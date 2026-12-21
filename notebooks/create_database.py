import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("bluestock_mf.db")

# Read schema.sql file
with open("sql/schema.sql", "r") as file:
    schema = file.read()

# Execute SQL commands
conn.executescript(schema)

print("Database and tables created successfully!")

# Close connection
conn.close()

import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

cursor = conn.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table';
""")

tables = cursor.fetchall()

print("Tables in Database:")
for table in tables:
    print(table[0])

conn.close()