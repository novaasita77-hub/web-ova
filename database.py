import sqlite3

def init_db():
    conn = sqlite3.connect("chat.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_text TEXT,
            bot_text TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_chat(user, bot):
    conn = sqlite3.connect("chat.db")
    c = conn.cursor()

    c.execute("INSERT INTO chats (user_text, bot_text) VALUES (?, ?)", (user, bot))

    conn.commit()
    conn.close()