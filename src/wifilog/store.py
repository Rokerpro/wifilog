import sqlite3
def connect():
    db = sqlite3.connect("wifilog.db")
    db.execute("CREATE TABLE IF NOT EXISTS sample (time REAL, wifi_name TEXT, signal REAL, r_loss REAL,r_avg REAL,net_loss REAL,net_avg REAL)")
    db.commit()
    return db

def save(db, row):
    db.execute("INSERT INTO sample VALUES (?, ?, ?, ?, ?, ?, ?)", row)
    db.commit()