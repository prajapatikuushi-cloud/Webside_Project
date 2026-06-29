import streamlit as st
import sqlite3
from datetime import date


def local_css(file_name: str):
    try:
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("CSS file not found: style.css")

# -----------------------------
# Database Connection
# -----------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

# Create Booking Table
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
conn.commit()

# -----------------------------
# Page Settings
# -----------------------------
st.set_page_config(
    page_title="Travel Management System",
    page_icon="✈️",
    layout="wide"
)

local_css("style.css")

# -----------------------------
# Sidebar
# -----------------------------
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Book Trip", "View Bookings", "About"]
)

# -----------------------------
# Home Page
# -----------------------------
if menu == "Home":

    st.title("🌍 Travel Management System")
    st.markdown("---")

    st.image(
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
        use_container_width=True
    )

    st.header("Welcome")

    st.write("""
    Plan your dream vacation easily.

    ✔️ Hotel Booking
    ✔️ Transport Booking
    ✔️ Tour Packages
    ✔️ Easy Reservation
    """)

# -----------------------------
# Booking Page
# -----------------------------
elif menu == "Book Trip":

    st.title("✈️ Book Your Trip")

    name = st.text_input("Full Name")

    email = st.text_input("Email")

    phone = st.text_input("Mobile Number")

    destination = st.selectbox(
        "Destination",
        [
            "Goa",
            "Manali",
            "Kashmir",
            "Jaipur",
            "Dubai"
        ]
    )

    transport = st.selectbox(
        "Transport",
        [
            "Flight",
            "Train",
            "Bus"
        ]
    )

    hotel = st.selectbox(
        "Hotel",
        [
            "3 Star",
            "4 Star",
            "5 Star"
        ]
    )

    members = st.number_input(
        "Number of Members",
        1,
        20,
        1
    )

    travel_date = st.date_input(
        "Travel Date",
        date.today()
    )

    if st.button("Book Now"):

        cursor.execute("""
        INSERT INTO bookings(
        name,email,phone,destination,
        transport,hotel,members,travel_date
        )
        VALUES(?,?,?,?,?,?,?,?)
        """, (
            name,
            email,
            phone,
            destination,
            transport,
            hotel,
            members,
            str(travel_date)
        ))

        conn.commit()

        st.success("✅ Booking Successful!")

# -----------------------------
# View Bookings
# -----------------------------
elif menu == "View Bookings":

    st.title("📋 Booking History")

    data = cursor.execute(
        "SELECT * FROM bookings"
    ).fetchall()

    if data:
        st.table(data)
    else:
        st.warning("No Booking Found")

# -----------------------------
# About
# -----------------------------
else:

    st.title("About Project")

    st.write("""
    ## Travel Management System

    Developed Using

    - Python
    - Streamlit
    - SQLite

    Features

    ✔️ Booking
    ✔️ Hotel Selection
    ✔️ Transport
    ✔️ Database Storage

    Developed for BCA Major Project.
    """)