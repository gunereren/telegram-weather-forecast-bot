import sqlite3
import pandas as pd


def init_db():
    conn = sqlite3.connect("chat_ids.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id INTEGER UNIQUE,
            first_name TEXT,
            username TEXT,
            city TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_user(chat_id, first_name, username, city):
    conn = sqlite3.connect("chat_ids.db")
    c = conn.cursor()
    try:
        c.execute("""
            INSERT INTO users (chat_id, first_name, username, city)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET city=excluded.city
        """, (chat_id, first_name, username, city))
        conn.commit()
    except Exception as e:
        print("DB hatası:", e)
    finally:
        conn.close()

def db_to_df():
    # Burada db de bulunan veriler DataFrame'e dönüştürülüp return edilecek
    conn = sqlite3.connect("chat_ids.db")
    df = pd.read_sql_query("SELECT * FROM users", conn)
    conn.close()
    return df