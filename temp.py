import sqlite3
import pandas as pd


conn = sqlite3.connect("chat_ids.db")
df = pd.read_sql_query("SELECT * FROM users", conn)
print(df["chat_id"])
conn.close()
