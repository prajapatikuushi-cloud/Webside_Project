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
    fullname TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")
conn.commit()

# -----------------------------
# Page Settings
# -----------------------------
st.set_page_config(
    page_title="Signup",
    page_icon="📝"
)

st.title("📝 Create Your Account")
st.markdown("---")

# -----------------------------
# Signup Form
# -----------------------------
fullname = st.text_input("👤 Full Name")
email = st.text_input("📧 Email")
password = st.text_input("🔑 Password", type="password")
confirm_password = st.text_input("🔒 Confirm Password", type="password")

# -----------------------------
# Signup Button
# -----------------------------
if st.button("Create Account"):

    if fullname == "" or email == "" or password == "":
        st.warning("Please fill all fields.")

    elif password != confirm_password:
        st.error("Passwords do not match.")

    else:
        try:
            cursor.execute(
                """
                INSERT INTO users(fullname,email,password)
                VALUES(?,?,?)
                """,
                (fullname, email, password)
            )

            conn.commit()

            st.success("✅ Account Created Successfully!")
            st.info("Now go to the Login page and sign in.")

        except sqlite3.IntegrityError:
            st.error("This email is already registered.")

st.markdown("---")
st.write("Already have an account? Open the Login page from the sidebar.")