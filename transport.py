import streamlit as st
import sqlite3
from datetime import date

# Page Configuration
st.set_page_config(
    page_title="Transport Booking",
    page_icon="🚌",
    layout="wide"
)

st.title("🚌 Transport Booking")
st.markdown("---")

# Database Connection
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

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

conn.commit()

# Booking Form
name = st.text_input("Full Name")
email = st.text_input("Email")

transport = st.selectbox(
    "Select Transport",
    [
        "Flight ✈️",
        "Train 🚆",
        "Bus 🚌",
        "Car 🚗"
    ]
)

source = st.text_input("Source City")
destination = st.text_input("Destination City")

travel_date = st.date_input("Travel Date", date.today())

if st.button("Book Transport"):

    cursor.execute("""
    INSERT INTO transport_bookings
    (name,email,transport,source,destination,travel_date)
    VALUES(?,?,?,?,?,?)
    """,
    (
        name,
        email,
        transport,
        source,
        destination,
        str(travel_date)
    ))

    conn.commit()

    st.success("✅ Transport Booked Successfully!")

st.markdown("---")
st.subheader("Transport Booking History")

data = cursor.execute(
    "SELECT * FROM transport_bookings"
).fetchall()

if data:
    st.table(data)
else:
    st.info("No Transport Booking Found.")

conn.close()