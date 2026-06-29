import streamlit as st
import sqlite3

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Booking History",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Booking History")
st.markdown("---")

# -----------------------------
# Database Connection
# -----------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

# -----------------------------
# Trip Bookings
# -----------------------------
st.subheader("✈️ Trip Bookings")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    destination TEXT,
    transport TEXT,
    hotel TEXT,
    members INTEGER,
    travel_date TEXT
)
""")

trip_data = cursor.execute(
    "SELECT * FROM bookings ORDER BY id DESC"
).fetchall()

if trip_data:
    st.dataframe(
        trip_data,
        use_container_width=True
    )
else:
    st.info("No Trip Bookings Found.")

st.markdown("---")

# -----------------------------
# Hotel Bookings
# -----------------------------
st.subheader("🏨 Hotel Bookings")

cursor.execute("""
CREATE TABLE IF NOT EXISTS hotel_bookings(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    hotel_name TEXT,
    room_type TEXT,
    guests INTEGER,
    check_in TEXT,
    check_out TEXT
)
""")

hotel_data = cursor.execute(
    "SELECT * FROM hotel_bookings ORDER BY id DESC"
).fetchall()

if hotel_data:
    st.dataframe(
        hotel_data,
        use_container_width=True
    )
else:
    st.info("No Hotel Bookings Found.")

st.markdown("---")

# -----------------------------
# Transport Bookings
# -----------------------------
st.subheader("🚌 Transport Bookings")

cursor.execute("""
CREATE TABLE IF NOT EXISTS transport_bookings(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    transport TEXT,
    source TEXT,
    destination TEXT,
    travel_date TEXT
)
""")

transport_data = cursor.execute(
    "SELECT * FROM transport_bookings ORDER BY id DESC"
).fetchall()

if transport_data:
    st.dataframe(
        transport_data,
        use_container_width=True
    )
else:
    st.info("No Transport Bookings Found.")

st.markdown("---")

# -----------------------------
# Payment History
# -----------------------------
st.subheader("💳 Payment History")

cursor.execute("""
CREATE TABLE IF NOT EXISTS payments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    email TEXT,
    amount REAL,
    payment_method TEXT,
    payment_date TEXT,
    status TEXT
)
""")

payment_data = cursor.execute(
    "SELECT * FROM payments ORDER BY id DESC"
).fetchall()

if payment_data:
    st.dataframe(
        payment_data,
        use_container_width=True
    )
else:
    st.info("No Payment History Found.")

conn.close()