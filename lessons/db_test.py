import sqlite3
conn = sqlite3.connect('test.db')
cursor = conn.cursor()

cursor.execute("select * from notes")
rows = cursor.fetchall()


print("Все заметки:")
for row in rows:
    print(row)

cursor.execute(
    "insert into notes (text, created_at) values (?, ?)",
    ("Новая заметка из Python", "2026-11-17")
)
conn.commit()

cursor.execute("select * from notes")
for row in cursor.fetchall():
    print(row)

conn.close()
