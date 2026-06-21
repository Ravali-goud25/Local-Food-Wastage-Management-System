import streamlit as st

from data_loader import (
    providers,
    receivers,
    food,
    claims
)

st.set_page_config(
    page_title="Local Food Wastage Management System",
    page_icon="🍱",
    layout="wide"
)

st.title("🍱 Local Food Wastage Management System")

st.markdown("""
### Reducing Food Waste Through Smart Redistribution

This platform connects food providers and food receivers,
helping reduce food wastage and improve food accessibility
through data-driven decision making.
""")

provider_count = len(providers)
receiver_count = len(receivers)
food_count = len(food)
claims_count = len(claims)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Providers", provider_count)

with col2:
    st.metric("Receivers", receiver_count)

with col3:
    st.metric("Food Listings", food_count)

with col4:
    st.metric("Claims", claims_count)

st.divider()

left, right = st.columns([2, 1])

with left:

    st.subheader("📌 Project Overview")

    st.markdown("""
    This system helps reduce food wastage by connecting:

    - Restaurants
    - Supermarkets
    - Grocery Stores
    - Catering Services

    with:

    - NGOs
    - Charities
    - Shelters
    - Individuals

    The platform enables food donation tracking,
    food claiming, analysis, reporting, and
    decision support using SQL Server and Streamlit.
    """)

with right:

    st.subheader("📊 Key Findings")

    st.info("""
    • Total Food Quantity: 25,794

    • Average Quantity: 25.79

    • Top Provider Type:
      Supermarket

    • Top Receiver Type:
      NGO

    • Most Claimed Food:
      Vegetarian

    • Most Claimed Meal:
      Breakfast
    """)

st.divider()

st.subheader("🗄 Application Status")

st.success("Data Loaded Successfully")

st.divider()

st.caption(
    "Built using Python, Pandas, SQL Server, PyODBC, SQLAlchemy and Streamlit"
)