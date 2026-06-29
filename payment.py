import streamlit as st
import sqlite3
from datetime import datetime

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Payment",
    page_icon="💳",
    layout="wide"
)

st.title("💳 Payment")
st.markdown("---")

# -----------------------------
# Database Connection
# -----------------------------
conn = sqlite3.connect("travel.db", check_same_thread=False)
cursor = conn.cursor()

# Create Payment Table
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

conn.commit()

# -----------------------------
# Payment Form
# -----------------------------
st.subheader("Complete Your Payment")

name = st.text_input("Customer Name")
email = st.text_input("Email")

amount = st.number_input(
    "Amount (₹)",
    min_value=100.0,
    value=1000.0,
    step=100.0
)

payment_method = st.selectbox(
    "Payment Method",
    [
        "UPI",
        "Credit Card",
        "Debit Card",
        "Net Banking",
        "Cash"
    ]
)

# -----------------------------
# Pay Button
# -----------------------------
if st.button("Pay Now"):

    payment_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    cursor.execute("""
    INSERT INTO payments(
        customer_name,
        email,
        amount,
        payment_method,
        payment_date,
        status
    )
    VALUES(?,?,?,?,?,?)
    """, (
        name,
        email,
        amount,
        payment_method,
        payment_date,
        "Success"
    ))

    conn.commit()

    st.success("✅ Payment Successful!")
    st.balloons()

# -----------------------------
# Payment History
# -----------------------------
st.markdown("---")
st.subheader("Payment History")

payments = cursor.execute(
    "SELECT * FROM payments ORDER BY id DESC"
).fetchall()

if payments:
    st.table(payments)
else:
    st.info("No Payment Records Found.")

conn.close()