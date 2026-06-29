import streamlit as st
import sqlite3
from datetime import date

# ------------------------------------
# Page Configuration
# ------------------------------------
st.set_page_config(
    page_title="Hotel Booking",
    page_icon="🏨",
    layout="wide"
)

st.title("🏨 Hotel Booking")
st.markdown("---")

# ------------------------------------
# Database Connection
# ------------------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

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

conn.commit()

# ------------------------------------
# Booking Form
# ------------------------------------
st.subheader("Book Your Hotel")

name = st.text_input("Full Name")
email = st.text_input("Email")

hotel = st.selectbox(
    "Select Hotel",
    [
        "Taj Hotel",
        "The Oberoi",
        "Radisson Blu",
        "Marriott Hotel",
        "ITC Grand"
    ]
)

room = st.selectbox(
    "Room Type",
    [
        "Standard",
        "Deluxe",
        "Super Deluxe",
        "Suite"
    ]
)

guests = st.number_input(
    "Number of Guests",
    min_value=1,
    max_value=10,
    value=1
)

check_in = st.date_input(
    "Check-In Date",
    date.today()
)

check_out = st.date_input(
    "Check-Out Date",
    date.today()
)

# ------------------------------------
# Booking Button
# ------------------------------------
if st.button("Book Hotel"):

    cursor.execute("""
    INSERT INTO hotel_bookings
    (
    name,
    email,
    hotel_name,
    room_type,
    guests,
    check_in,
    check_out
    )
    VALUES(?,?,?,?,?,?,?)
    """,
    (
        name,
        email,
        hotel,
        room,
        guests,
        str(check_in),
        str(check_out)
    ))

    conn.commit()

    st.success("✅ Hotel Booked Successfully!")

# ------------------------------------
# View Hotel Bookings
# ------------------------------------
st.markdown("---")
st.subheader("Hotel Booking History")

data = cursor.execute(
    "SELECT * FROM hotel_bookings"
).fetchall()

if data:
    st.table(data)
else:
    st.info("No Hotel Bookings Found.")

conn.close()