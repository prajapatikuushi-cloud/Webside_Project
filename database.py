import sqlite3


def create_connection():
    conn = sqlite3.connect("travel.db", check_same_thread=False)
    return conn


def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    # Bookings Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT,
        destination TEXT,
        transport TEXT,
        hotel TEXT,
        members INTEGER,
        travel_date TEXT,
        booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def register_user(fullname, email, password):
    conn = create_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO users(fullname,email,password)
        VALUES(?,?,?)
        """, (fullname, email, password))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(email, password):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM users
    WHERE email=? AND password=?
    """, (email, password))

    user = cursor.fetchone()

    conn.close()

    return user


def add_booking(name, email, phone,
                destination,
                transport,
                hotel,
                members,
                travel_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO bookings
    (name,email,phone,destination,
     transport,hotel,members,travel_date)
    VALUES(?,?,?,?,?,?,?,?)
    """,
    (
        name,
        email,
        phone,
        destination,
        transport,
        hotel,
        members,
        travel_date
    ))

    conn.commit()
    conn.close()


def get_all_bookings():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bookings")

    data = cursor.fetchall()

    conn.close()

    return data


if __name__ == "__main__":
    create_tables()
    print("Database Created Successfully!")