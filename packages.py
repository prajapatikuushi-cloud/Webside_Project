import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Tour Packages",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Tour Packages")
st.markdown("---")

st.write("Choose your favourite destination and book your dream trip.")

# -----------------------------
# Tour Packages Data
# -----------------------------
packages = [
    {
        "name": "Goa",
        "days": "4 Days / 3 Nights",
        "price": "₹15,999",
        "hotel": "3 Star Hotel",
        "transport": "Flight"
    },
    {
        "name": "Manali",
        "days": "5 Days / 4 Nights",
        "price": "₹18,999",
        "hotel": "4 Star Hotel",
        "transport": "Bus"
    },
    {
        "name": "Kashmir",
        "days": "6 Days / 5 Nights",
        "price": "₹24,999",
        "hotel": "5 Star Hotel",
        "transport": "Flight"
    },
    {
        "name": "Jaipur",
        "days": "3 Days / 2 Nights",
        "price": "₹11,999",
        "hotel": "3 Star Hotel",
        "transport": "Train"
    },
    {
        "name": "Dubai",
        "days": "5 Days / 4 Nights",
        "price": "₹49,999",
        "hotel": "5 Star Luxury Hotel",
        "transport": "Flight"
    }
]

# -----------------------------
# Display Packages
# -----------------------------
for package in packages:

    with st.container():

        st.subheader(f"✈️ {package['name']}")

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"📅 Duration : {package['days']}")
            st.write(f"🏨 Hotel : {package['hotel']}")
            st.write(f"🚗 Transport : {package['transport']}")

        with col2:
            st.write(f"💰 Price : {package['price']}")

            if st.button(f"Book {package['name']}", key=package["name"]):
                st.success(
                    f"{package['name']} package selected successfully!"
                )

        st.markdown("---")

# -----------------------------
# Footer
# -----------------------------
st.info("For booking, open the 'Book Trip' page from the sidebar.")