import streamlit as st
import sqlite3

# -----------------------------
# Database Connection
# -----------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

# Create Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT,
    email TEXT UNIQUE,
    password TEXT
)
""")
conn.commit()

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Login",
    page_icon="🔐"
)

st.title("🔐 User Login")
st.markdown("---")

# -----------------------------
# Login Form
# -----------------------------
email = st.text_input("📧 Email")
password = st.text_input("🔑 Password", type="password")

if st.button("Login"):

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    if user:
        st.success(f"Welcome, {user[1]}! 🎉")
        st.info("Login Successful")
    else:
        st.error("Invalid Email or Password")

st.markdown("---")
st.write("Don't have an account? Go to the Signup page.")