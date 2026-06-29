import streamlit as st

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Home",
    page_icon="🏠",
    layout="wide"
)

# -----------------------------------
# Custom CSS
# -----------------------------------
st.markdown("""
<style>
.hero{
    background: linear-gradient(90deg,#0D6EFD,#4DA8FF);
    color:white;
    padding:30px;
    border-radius:15px;
    text-align:center;
}
.card{
    background:#F8F9FA;
    padding:20px;
    border-radius:10px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.2);
    margin-bottom:15px;
}
.footer{
    text-align:center;
    color:gray;
    margin-top:30px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# Hero Section
# -----------------------------------
st.markdown("""
<div class="hero">
<h1>✈️ Travel Management System</h1>
<h3>Explore the World with Comfort & Safety</h3>
<p>Book Hotels • Flights • Tour Packages • Transport</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# -----------------------------------
# Popular Destinations
# -----------------------------------
st.header("🌍 Popular Destinations")

col1, col2, col3 = st.columns(3)

with col1:
    st.image(
        "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2",
        use_container_width=True
    )
    st.subheader("Goa")
    st.write("Enjoy beautiful beaches and nightlife.")

with col2:
    st.image(
        "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
        use_container_width=True
    )
    st.subheader("Manali")
    st.write("Experience mountains and snowfall.")

with col3:
    st.image(
        "https://images.unsplash.com/photo-1469854523086-cc02fe5d8800",
        use_container_width=True
    )
    st.subheader("Kashmir")
    st.write("Heaven on Earth with amazing views.")

st.divider()

# -----------------------------------
# Services
# -----------------------------------
st.header("✨ Our Services")

c1, c2, c3 = st.columns(3)

with c1:
    st.info("🏨 Hotel Booking")

with c2:
    st.info("✈️ Flight Booking")

with c3:
    st.info("🚌 Bus & Train Booking")

st.divider()

# -----------------------------------
# Why Choose Us
# -----------------------------------
st.header("⭐ Why Choose Us?")

st.success("✔️ Best Tour Packages")
st.success("✔️ Affordable Prices")
st.success("✔️ Secure Booking")
st.success("✔️ 24×7 Customer Support")

st.divider()

# -----------------------------------
# Contact
# -----------------------------------
st.header("📞 Contact Us")

st.write("📧 Email : travel@gmail.com")
st.write("📱 Phone : +91 9327349188")
st.write("🌐 Website : www.travelmanagement.com")

st.markdown("""
<div class="footer">
© 2026 Travel Management System | Developed in Python & Streamlit
</div>
""", unsafe_allow_html=True)