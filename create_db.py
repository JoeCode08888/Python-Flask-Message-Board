import sqlite3

conn=sqlite3.connect("messages.db")
conn.execute('''
CREATE TABLE messages(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    content TEXT NOT NULL
)
''')
conn.commit()
conn.close()

print("資料庫已建立")