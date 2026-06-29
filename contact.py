import streamlit as st
import sqlite3
from datetime import datetime

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Contact Us",
    page_icon="📞",
    layout="wide"
)

st.title("📞 Contact Us")
st.markdown("---")

st.write("If you have any questions, suggestions, or complaints, please contact us.")

# -----------------------------------
# Database Connection
# -----------------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

# Create Contact Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS contact_messages(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    subject TEXT,
    message TEXT,
    date TEXT
)
""")

conn.commit()

# -----------------------------------
# Contact Form
# -----------------------------------
name = st.text_input("Full Name")
email = st.text_input("Email")
subject = st.text_input("Subject")
message = st.text_area("Message")

if st.button("Send Message"):

    if name and email and subject and message:

        cursor.execute("""
        INSERT INTO contact_messages
        (name,email,subject,message,date)
        VALUES(?,?,?,?,?)
        """,
        (
            name,
            email,
            subject,
            message,
            datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        ))

        conn.commit()

        st.success("✅ Your message has been sent successfully!")

    else:
        st.warning("Please fill all fields.")

st.markdown("---")

# -----------------------------------
# Company Information
# -----------------------------------
st.subheader("Company Details")

st.write("🏢 Travel Management System")
st.write("📍 Ahmedabad, Gujarat, India")
st.write("📞 +91 9876543210")
st.write("📧 travelmanagement@gmail.com")
st.write("🌐 www.travelmanagement.com")

st.markdown("---")

# -----------------------------------
# Footer
# -----------------------------------
st.caption("© 2026 Travel Management System | Developed using Python, Streamlit & SQLite")

conn.close()