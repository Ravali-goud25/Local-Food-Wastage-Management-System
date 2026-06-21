import streamlit as st
import pandas as pd

from db_connection import get_connection

st.set_page_config(
    page_title="Local Food Wastage Management System",
    page_icon="🍱",
    layout="wide"
)

conn = get_connection()

# =========================
# TITLE
# =========================

st.title("🍱 Local Food Wastage Management System")

st.markdown("""
### Reducing Food Waste Through Smart Redistribution

This platform connects food providers and food receivers,
helping reduce food wastage and improve food accessibility
through data-driven decision making.
""")

# =========================
# KPI SECTION
# =========================

provider_count = pd.read_sql(
    "SELECT COUNT(*) AS cnt FROM Providers",
    conn
).iloc[0]["cnt"]

receiver_count = pd.read_sql(
    "SELECT COUNT(*) AS cnt FROM Receivers",
    conn
).iloc[0]["cnt"]

food_count = pd.read_sql(
    "SELECT COUNT(*) AS cnt FROM Food_Listings",
    conn
).iloc[0]["cnt"]

claims_count = pd.read_sql(
    "SELECT COUNT(*) AS cnt FROM Claims",
    conn
).iloc[0]["cnt"]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Providers",
        provider_count
    )

with col2:
    st.metric(
        "Receivers",
        receiver_count
    )

with col3:
    st.metric(
        "Food Listings",
        food_count
    )

with col4:
    st.metric(
        "Claims",
        claims_count
    )

st.divider()

# =========================
# PROJECT OVERVIEW
# =========================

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

# =========================
# DATABASE STATUS
# =========================

st.subheader("🗄 Database Status")

st.success("Connected Successfully to SQL Server (FoodWasteDB)")

st.divider()

# =========================
# FOOTER
# =========================

st.caption(
    "Built using Python, Pandas, SQL Server, PyODBC, SQLAlchemy and Streamlit"
)