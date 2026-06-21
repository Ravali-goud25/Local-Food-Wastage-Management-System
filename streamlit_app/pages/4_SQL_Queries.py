import streamlit as st
import pandas as pd

from data_loader import (
    providers,
    receivers,
    food,
    claims
)

st.set_page_config(
    page_title="SQL Business Queries",
    page_icon="🗄️",
    layout="wide"
)

st.title("🗄️ SQL Business Queries Dashboard")

queries = [

    "Query 1 - Providers by Type",
    "Query 2 - Receivers by Type",
    "Query 3 - Food Listings by Food Type",
    "Query 4 - Food Listings by Meal Type",
    "Query 5 - Total Food Quantity",
    "Query 6 - Average Quantity",
    "Query 7 - Top Providers",
    "Query 8 - Claim Status",
    "Query 9 - Top Provider Cities",
    "Query 10 - Top Receiver Cities",
    "Query 11 - Top Cities by Food Listings",
    "Query 12 - Quantity by Provider Type",
    "Query 13 - Avg Quantity by Food Type",
    "Query 14 - Avg Quantity by Meal Type",
    "Query 15 - Food Type Most Claimed",
    "Query 16 - Meal Type Most Claimed",
    "Query 17 - Receiver Type Claims",
    "Query 18 - Claim Success Rate",
    "Query 19 - Top Receivers",
    "Query 20 - Provider Performance"
]

selected = st.selectbox(
    "Select Business Query",
    queries
)

# =====================================
# QUERY 1
# =====================================

if selected == "Query 1 - Providers by Type":

    result = (
        providers["Type"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "Type",
        "Provider_Count"
    ]

# =====================================
# QUERY 2
# =====================================

elif selected == "Query 2 - Receivers by Type":

    result = (
        receivers["Type"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "Type",
        "Receiver_Count"
    ]

# =====================================
# QUERY 3
# =====================================

elif selected == "Query 3 - Food Listings by Food Type":

    result = (
        food["Food_Type"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "Food_Type",
        "Total_Listings"
    ]

# =====================================
# QUERY 4
# =====================================

elif selected == "Query 4 - Food Listings by Meal Type":

    result = (
        food["Meal_Type"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "Meal_Type",
        "Total_Listings"
    ]

# =====================================
# QUERY 5
# =====================================

elif selected == "Query 5 - Total Food Quantity":

    result = pd.DataFrame({
        "Total_Food_Quantity":
        [food["Quantity"].sum()]
    })

# =====================================
# QUERY 6
# =====================================

elif selected == "Query 6 - Average Quantity":

    result = pd.DataFrame({
        "Average_Quantity":
        [round(food["Quantity"].mean(),2)]
    })

# =====================================
# QUERY 7
# =====================================

elif selected == "Query 7 - Top Providers":

    merged = food.merge(
        providers,
        on="Provider_ID"
    )

    result = (
        merged.groupby("Name")["Quantity"]
        .sum()
        .reset_index()
        .rename(
            columns={
                "Quantity":
                "Total_Quantity"
            }
        )
        .sort_values(
            "Total_Quantity",
            ascending=False
        )
        .head(10)
    )

# =====================================
# QUERY 8
# =====================================

elif selected == "Query 8 - Claim Status":

    result = (
        claims["Status"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "Status",
        "Total_Claims"
    ]

# =====================================
# QUERY 9
# =====================================

elif selected == "Query 9 - Top Provider Cities":

    result = (
        providers["City"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    result.columns = [
        "City",
        "Provider_Count"
    ]

# =====================================
# QUERY 10
# =====================================

elif selected == "Query 10 - Top Receiver Cities":

    result = (
        receivers["City"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    result.columns = [
        "City",
        "Receiver_Count"
    ]

# =====================================
# QUERY 11
# =====================================

elif selected == "Query 11 - Top Cities by Food Listings":

    result = (
        food["Location"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    result.columns = [
        "Location",
        "Food_Listing_Count"
    ]

# =====================================
# QUERY 12
# =====================================

elif selected == "Query 12 - Quantity by Provider Type":

    result = (
        food.groupby("Provider_Type")
        ["Quantity"]
        .sum()
        .reset_index()
        .sort_values(
            "Quantity",
            ascending=False
        )
        .rename(
            columns={
                "Quantity":
                "Total_Quantity"
            }
        )
    )

# =====================================
# QUERY 13
# =====================================

elif selected == "Query 13 - Avg Quantity by Food Type":

    result = (
        food.groupby("Food_Type")
        ["Quantity"]
        .mean()
        .reset_index()
        .round(2)
    )

# =====================================
# QUERY 14
# =====================================

elif selected == "Query 14 - Avg Quantity by Meal Type":

    result = (
        food.groupby("Meal_Type")
        ["Quantity"]
        .mean()
        .reset_index()
        .round(2)
    )

# =====================================
# QUERY 15
# =====================================

elif selected == "Query 15 - Food Type Most Claimed":

    merged = claims.merge(
        food[["Food_ID","Food_Type"]],
        on="Food_ID"
    )

    result = (
        merged.groupby("Food_Type")
        .size()
        .reset_index(
            name="Total_Claims"
        )
        .sort_values(
            "Total_Claims",
            ascending=False
        )
    )

# =====================================
# QUERY 16
# =====================================

elif selected == "Query 16 - Meal Type Most Claimed":

    merged = claims.merge(
        food[["Food_ID","Meal_Type"]],
        on="Food_ID"
    )

    result = (
        merged.groupby("Meal_Type")
        .size()
        .reset_index(
            name="Total_Claims"
        )
        .sort_values(
            "Total_Claims",
            ascending=False
        )
    )

# =====================================
# QUERY 17
# =====================================

elif selected == "Query 17 - Receiver Type Claims":

    merged = claims.merge(
        receivers[
            ["Receiver_ID","Type"]
        ],
        on="Receiver_ID"
    )

    result = (
        merged.groupby("Type")
        .size()
        .reset_index(
            name="Total_Claims"
        )
        .sort_values(
            "Total_Claims",
            ascending=False
        )
    )

# =====================================
# QUERY 18
# =====================================

elif selected == "Query 18 - Claim Success Rate":

    completed = (
        claims["Status"]
        == "Completed"
    ).sum()

    rate = round(
        completed /
        len(claims) * 100,
        2
    )

    result = pd.DataFrame({
        "Success_Rate_%":[rate]
    })

# =====================================
# QUERY 19
# =====================================

elif selected == "Query 19 - Top Receivers":

    merged = claims.merge(
        receivers,
        on="Receiver_ID"
    )

    result = (
        merged.groupby("Name")
        .size()
        .reset_index(
            name="Total_Claims"
        )
        .sort_values(
            "Total_Claims",
            ascending=False
        )
        .head(10)
    )

# =====================================
# QUERY 20
# =====================================

else:

    merged = food.merge(
        providers,
        on="Provider_ID"
    )

    result = (
        merged.groupby("Name")
        .agg(
            Total_Listings=("Food_ID","count"),
            Total_Quantity=("Quantity","sum")
        )
        .reset_index()
        .sort_values(
            "Total_Quantity",
            ascending=False
        )
        .head(10)
    )

st.subheader(selected)

st.dataframe(
    result,
    use_container_width=True
)

csv = result.to_csv(
    index=False
)

st.download_button(
    "📥 Download Result",
    csv,
    file_name="query_result.csv",
    mime="text/csv"
)