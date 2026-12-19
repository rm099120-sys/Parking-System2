import sqlite3
from datetime import datetime
from .database import connect

# ================= USERS =================
def user_exists(username):
    username = username.strip()
    conn = connect()
    try:
        row = conn.execute(
            "SELECT 1 FROM USERS WHERE username = ?",
            (username,)
        ).fetchone()
        return row is not None
    finally:
        conn.close()


def add_user(username, password):
    username = username.strip()
    if not username:
        return False

    conn = connect()
    try:
        conn.execute(
            "INSERT INTO USERS (username, password_hash) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def register_password(username, password, confirm_password):
    username = username.strip()

    if not username:
        return False, "Username is required"
    if password != confirm_password:
        return False, "The passwords do not match."
    if len(password) < 8:
        return False, "The password must be at least 8 characters long."

    if add_user(username, password):
        return True, "Registration successful"

    return False, "The username already exists."


def verify_user(username, password):
    username = username.strip()
    conn = connect()
    try:
        row = conn.execute(
            "SELECT user_id, password_hash FROM USERS WHERE username = ?",
            (username,)
        ).fetchone()

        if row and row["password_hash"] == password:
            return True, row["user_id"]

        return False, None
    finally:
        conn.close()


# ================= CARS =================
def insert_user(username, password):
    conn = connect()
    try:
        with conn:
         cursor = conn.execute(
            "INSERT INTO USERS (username, password_hash) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        return cursor.lastrowid
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}")
        return None
    finally:
        conn.close()


def insert_car(plate_number, phone_number, user_ID, owner_name=""):
    plate_number = plate_number.upper()
    phone_number = phone_number.strip()
    owner_name = owner_name.strip()

    conn = connect()
    try:
        conn.execute("""
            INSERT INTO cars (plate_number, phone_number, user_id, owner_name)
            VALUES (?, ?, ?, ?)
        """, (plate_number, phone_number, user_ID, owner_name))
        conn.commit()
        return True
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}")
        return False
    finally:
        conn.close()


def get_car_by_User(user_ID):
    conn = connect()
    try:
        return conn.execute(
            "SELECT * FROM cars WHERE user_id = ?",
            (user_ID,)
        ).fetchall()
    finally:
        conn.close()
def get_car_by_plate(plate_number):
    conn = connect()
    try:
        return conn.execute(
            "SELECT * FROM cars WHERE plate_number = ?",
            (plate_number.upper(),)
        ).fetchone()
    finally:
        conn.close()

def get_all_car():
    conn = connect()
    try:
        return conn.execute("SELECT * FROM cars").fetchall()
    finally:
        conn.close()


# ================= PARKING_SLOTS =================
def seed_slots(slot_numbers: list[str]) -> None:
    conn = connect()
    try:
        for s in slot_numbers:
            code = s.strip().upper()
            if code:
                conn.execute(
                    """
                    INSERT OR IGNORE INTO PARKING_SLOTS (slot_number, status)
                    VALUES (?, 'available')
                    """,
                    (code,)
                )
        conn.commit()
    finally:
        conn.close()


def get_all_slots():
    conn = connect()
    try:
        return conn.execute("""SELECT slot_id, slot_number, status FROM PARKING_SLOTS ORDER BY slot_id""").fetchall()
    finally:
        conn.close()


def get_available_slots():
    conn = connect()
    try:
        return conn.execute("""SELECT slot_id, slot_number, status FROM PARKING_SLOTS WHERE status = 'available' ORDER BY slot_id""").fetchall()
    finally:
        conn.close()


def set_slot_status(slot_id: int, status: str) -> None:
    conn = connect()
    try:
        conn.execute(
            "UPDATE PARKING_SLOTS SET status = ? WHERE slot_id = ?",
            (status, slot_id)
        )
        conn.commit()
    finally:
        conn.close()


# ================= PARKING_RECORDS =================
def park_car(car_id: int, slot_id: int, entry_time=None):
    now_str = entry_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = connect()
    try:
        conn.execute(
            """INSERT INTO PARKING_RECORDS (car_id, slot_id, entry_time, exit_time, fee)VALUES (?, ?, ?, NULL, 0)""",
            (car_id, slot_id, now_str)
        )
        conn.execute(
            "UPDATE PARKING_SLOTS SET status = 'occupied' WHERE slot_id = ?",
            (slot_id,)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        conn.rollback()
        return False
    finally:
        conn.close()


def exit_car(record_id: int, hourly_rate: float = 20.0, exit_time=None):
    exit_dt = (
        datetime.strptime(exit_time, "%Y-%m-%d %H:%M:%S")
        if exit_time else datetime.now()
    )
    exit_str = exit_dt.strftime("%Y-%m-%d %H:%M:%S")

    conn = connect()
    try:
        row = conn.execute(
            """SELECT slot_id, entry_time FROM PARKING_RECORDS WHERE record_id = ? AND exit_time IS NULL""",
            (record_id,)
        ).fetchone()

        if not row:
            return False

        slot_id = row["slot_id"]
        entry_str = row["entry_time"]

        try:
            entry_dt = datetime.strptime(entry_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            entry_dt = exit_dt

        diff_seconds = max(0, (exit_dt - entry_dt).total_seconds())
        hours = max(
            1,
            int(diff_seconds // 3600) +
            (1 if diff_seconds % 3600 > 0 else 0)
        )
        fee = min(300, round(hours * hourly_rate, 2))

        conn.execute(
            """UPDATE PARKING_RECORDS SET exit_time = ?, fee = ? WHERE record_id = ?""",
            (exit_str, fee, record_id)
        )
        conn.execute(
            "UPDATE PARKING_SLOTS SET status = 'available' WHERE slot_id = ?",
            (slot_id,)
        )
        conn.commit()
        return True
    except sqlite3.Error:
        conn.rollback()
        return False
    finally:
        conn.close()


def get_active_parking():
    conn = connect()
    try:
        return conn.execute("""SELECT r.record_id, c.plate_number, c.owner_name,s.slot_number, r.entry_time FROM PARKING_RECORDS r JOIN cars c ON r.car_id = c.car_id JOIN PARKING_SLOTS s ON r.slot_id = s.slot_id WHERE r.exit_time IS NULL ORDER BY r.entry_time DESC""").fetchall()
    finally:
        conn.close()

def get_user_active_parking(user_id):
    conn = connect()
    try:
        return conn.execute("""
            SELECT r.record_id, c.plate_number, c.owner_name,
                   c.phone_number, s.slot_number, r.entry_time
            FROM PARKING_RECORDS r
            JOIN cars c ON r.car_id = c.car_id
            JOIN PARKING_SLOTS s ON r.slot_id = s.slot_id
            WHERE r.exit_time IS NULL AND c.user_id = ?
            ORDER BY r.entry_time DESC
        """, (user_id,)).fetchall()
    finally:
        conn.close()
        
def get_parking_history():
    conn = connect()
    try:
        return conn.execute("""SELECT r.record_id, c.plate_number, s.slot_number,r.entry_time, r.exit_time, r.fee FROM PARKING_RECORDS r JOIN cars c ON r.car_id = c.car_id JOIN PARKING_SLOTS s ON r.slot_id = s.slot_id ORDER BY r.record_id DESC""").fetchall()
    finally:
        conn.close()