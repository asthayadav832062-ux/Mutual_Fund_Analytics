import sqlite3

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

cursor = conn.cursor()

# Read SQL file
with open("sql/queries.sql", "r") as file:
    sql_script = file.read()

# Split queries
queries = sql_script.split(";")

# Execute each query
for i, query in enumerate(queries, start=1):
    if query.strip():
        print(f"\nQuery {i} Result:")
        cursor.execute(query)

        rows = cursor.fetchall()

        for row in rows[:10]:
            print(row)

conn.close()

print("\nAll queries executed successfully!")