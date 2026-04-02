import sqlite3

def get_temperatures():
    conn = sqlite3.connect("database/clima.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clima ORDER BY data_hora ASC ")
    data = cursor.fetchall()
    conn.close()
    
    temp = []
    for x in data:
        temp.append(x[2])

    return temp


def create_dataset(data, window_size = 5):
    X = []
    y = []

    for i in range(len(data) - window_size):
        X.append(data[i:i+window_size])
        y.append(data[i+window_size])

    return X, y
