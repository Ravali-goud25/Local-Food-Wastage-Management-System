import streamlit as st
import pandas as pd

from db_connection import get_connection

st.set_page_config(
    page_title="Food Listings",
    page_icon="🍱",
    layout="wide"
)

st.title("🍱 Food Listings")

conn = get_connection()

query = """
SELECT
    Food_ID,
    Food_Name,
    Quantity,
    FORMAT(Expiry_Date,'yyyy-MM-dd') AS Expiry_Date,
    Provider_Type,
    Location,
    Food_Type,
    Meal_Type
FROM Food_Listings
"""

food_df = pd.read_sql(query, conn)

# =====================================
# FILTER SECTION
# =====================================

st.subheader("🔍 Filter Food Listings")

col1, col2, col3, col4 = st.columns(4)

with col1:
    city_filter = st.selectbox(
        "City",
        ["All"] + sorted(food_df["Location"].unique().tolist())
    )

with col2:
    food_filter = st.selectbox(
        "Food Type",
        ["All"] + sorted(food_df["Food_Type"].unique().tolist())
    )

with col3:
    meal_filter = st.selectbox(
        "Meal Type",
        ["All"] + sorted(food_df["Meal_Type"].unique().tolist())
    )

with col4:
    provider_filter = st.selectbox(
        "Provider Type",
        ["All"] + sorted(food_df["Provider_Type"].unique().tolist())
    )

search_food = st.text_input(
    "🔎 Search Food Name"
)

# =====================================
# APPLY FILTERS
# =====================================

filtered_df = food_df.copy()

if city_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Location"] == city_filter
    ]

if food_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Food_Type"] == food_filter
    ]

if meal_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Meal_Type"] == meal_filter
    ]

if provider_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Provider_Type"] == provider_filter
    ]

if search_food:
    filtered_df = filtered_df[
        filtered_df["Food_Name"]
        .str.contains(search_food,
                      case=False,
                      na=False)
    ]

# =====================================
# KPI SECTION
# =====================================

colA, colB = st.columns(2)

with colA:
    st.metric(
        "Filtered Records",
        len(filtered_df)
    )

with colB:
    st.metric(
        "Total Quantity",
        int(filtered_df["Quantity"].sum())
        if len(filtered_df) > 0
        else 0
    )

# =====================================
# TABLE
# =====================================

st.subheader("📋 Available Food Listings")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# =====================================
# DOWNLOAD
# =====================================

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="food_listings.csv",
    mime="text/csv"
)