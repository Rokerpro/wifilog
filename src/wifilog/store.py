import time
from wifilog.collect import sample
import sqlite3
from pathlib import Path

DB = Path.home() / "wifilog.db"
def connect():
    db = sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS sample (time REAL, wifi_name TEXT, signal REAL, r_loss REAL,r_avg REAL,net_loss REAL,net_avg REAL)")
    db.commit()
    return db

def save(db, row):
    db.execute("INSERT INTO sample VALUES (?, ?, ?, ?, ?, ?, ?)", row)
    db.commit()

def record():
    db = connect()
    try:
        while True:
            row = sample()
            save(db,row)
            print(row)
            time.sleep(8)
    except KeyboardInterrupt:
        print("closed")

def latest(db):
    return db.execute("SELECT * FROM sample ORDER BY time DESC LIMIT 1").fetchone()

def history(db):
    return db.execute("SELECT r_avg, net_avg FROM sample ORDER BY time DESC LIMIT 60").fetchall()[::-1]

def hourly(db):
    return db.execute("""SELECT strftime('%H', time, 'unixepoch', 'localtime') AS hour, AVG(net_avg)
FROM sample GROUP BY hour ORDER BY hour""").fetchall()

