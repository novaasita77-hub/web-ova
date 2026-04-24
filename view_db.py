import sqlite3

conn = sqlite3.connect("chat.db")
c = conn.cursor()

for row in c.execute("SELECT * FROM chats"):
    print(row)

conn.close()