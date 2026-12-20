import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "parking.db"
)

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

# ================= CREATE TABLES =================
def create_tables():

    db = connect()
    cr = db.cursor()

    cr.execute("""
    CREATE TABLE IF NOT EXISTS USERS(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cr.execute("""
    CREATE TABLE IF NOT EXISTS cars(
        car_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        plate_number TEXT UNIQUE NOT NULL,
        phone_number TEXT NOT NULL,
        owner_name TEXT NOT NULL,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES USERS(user_id)
    )
    """)

    cr.execute("""
    CREATE TABLE IF NOT EXISTS PARKING_SLOTS(
        slot_id INTEGER PRIMARY KEY AUTOINCREMENT,
        slot_number TEXT UNIQUE NOT NULL,
        status TEXT NOT NULL DEFAULT 'available'
        CHECK(status IN ('available', 'occupied'))
    )
    """)

    cr.execute("""
    CREATE TABLE IF NOT EXISTS PARKING_RECORDS(
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        car_id INTEGER NOT NULL,
        slot_id INTEGER NOT NULL,
        entry_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        exit_time TEXT,
        fee REAL NOT NULL DEFAULT 0,
        FOREIGN KEY (car_id) REFERENCES cars(car_id),
        FOREIGN KEY (slot_id) REFERENCES PARKING_SLOTS(slot_id)
    )
    """)
# امنع استخدام نفس الركنة في نفس الوقت

    cr.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS unique_active_slot
    ON PARKING_RECORDS(slot_id)
    WHERE exit_time IS NULL
    """)
# امنع ركن نفس العربية في كذا ركنة في نفس الوقت

    cr.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS unique_active_car
    ON PARKING_RECORDS(car_id)
    WHERE exit_time IS NULL
    """)

    db.commit()
    db.close()


create_tables()
