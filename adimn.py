import streamlit as st
import sqlite3

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="👨‍💼",
    layout="wide"
)

st.title("👨‍💼 Admin Dashboard")
st.markdown("---")

# -----------------------------------
# Database Connection
# -----------------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

# -----------------------------------
# Total Users
# -----------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT,
    email TEXT,
    password TEXT
)
""")

total_users = cursor.execute(
    "SELECT COUNT(*) FROM users"
).fetchone()[0]

# -----------------------------------
# Total Trip Bookings
# -----------------------------------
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

total_trip = cursor.execute(
    "SELECT COUNT(*) FROM bookings"
).fetchone()[0]

# -----------------------------------
# Total Hotel Bookings
# -----------------------------------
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

total_hotel = cursor.execute(
    "SELECT COUNT(*) FROM hotel_bookings"
).fetchone()[0]

# -----------------------------------
# Total Transport Bookings
# -----------------------------------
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

total_transport = cursor.execute(
    "SELECT COUNT(*) FROM transport_bookings"
).fetchone()[0]

# -----------------------------------
# Total Payments
# -----------------------------------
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

total_payment = cursor.execute(
    "SELECT COUNT(*) FROM payments"
).fetchone()[0]

# -----------------------------------
# Dashboard Cards
# -----------------------------------
col1, col2 = st.columns(2)

with col1:
    st.metric("👥 Total Users", total_users)
    st.metric("✈️ Trip Bookings", total_trip)
    st.metric("🏨 Hotel Bookings", total_hotel)

with col2:
    st.metric("🚌 Transport Bookings", total_transport)
    st.metric("💳 Payments", total_payment)

st.markdown("---")

# -----------------------------------
# Show Users
# -----------------------------------
st.subheader("👥 Registered Users")

users = cursor.execute(
    "SELECT id, fullname, email FROM users"
).fetchall()

if users:
    st.dataframe(users, use_container_width=True)
else:
    st.info("No Users Found")

st.markdown("---")

# -----------------------------------
# Show Trip Bookings
# -----------------------------------
st.subheader("✈️ Trip Bookings")

bookings = cursor.execute(
    "SELECT * FROM bookings"
).fetchall()

if bookings:
    st.dataframe(bookings, use_container_width=True)
else:
    st.info("No Trip Bookings Found")

st.markdown("---")

# -----------------------------------
# Delete Trip Booking
# -----------------------------------
st.subheader("🗑️ Delete Booking")

booking_id = st.number_input(
    "Enter Booking ID",
    min_value=1,
    step=1
)

if st.button("Delete Booking"):

    cursor.execute(
        "DELETE FROM bookings WHERE id=?",
        (booking_id,)
    )

    conn.commit()

    st.success("Booking Deleted Successfully!")

conn.close()