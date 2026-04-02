import sqlite3

def create_db():
    conn = sqlite3.connect("database/clima.db")
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS clima (id INTEGER PRIMARY KEY AUTOINCREMENT, data_hora TEXT, temperatura REAL)")

    conn.commit()
    conn.close()

def insert_data(times, temps):
    conn = sqlite3.connect("database/clima.db")
    cursor = conn.cursor()

    for t, temp in zip(times, temps):
        cursor.execute("INSERT INTO clima (data_hora, temperatura) VALUES (?,?)", (t, temp))

    conn.commit()
    conn.close()