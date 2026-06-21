import streamlit as st
import pandas as pd

from db_connection import get_connection

st.set_page_config(
    page_title="SQL Queries",
    layout="wide"
)

st.title("🗄️ SQL Business Queries")

conn = get_connection()

queries = {

    "Query 1 - Providers by Type":
    """
    SELECT
        Type,
        COUNT(*) AS Provider_Count
    FROM Providers
    GROUP BY Type
    ORDER BY Provider_Count DESC
    """,

    "Query 2 - Receivers by Type":
    """
    SELECT
        Type,
        COUNT(*) AS Receiver_Count
    FROM Receivers
    GROUP BY Type
    ORDER BY Receiver_Count DESC
    """,

    "Query 3 - Food Listings by Food Type":
    """
    SELECT
        Food_Type,
        COUNT(*) AS Total_Listings
    FROM Food_Listings
    GROUP BY Food_Type
    ORDER BY Total_Listings DESC
    """,

    "Query 4 - Food Listings by Meal Type":
    """
    SELECT
        Meal_Type,
        COUNT(*) AS Total_Listings
    FROM Food_Listings
    GROUP BY Meal_Type
    ORDER BY Total_Listings DESC
    """,

    "Query 5 - Total Food Quantity":
    """
    SELECT
        SUM(Quantity) AS Total_Food_Quantity
    FROM Food_Listings
    """,

    "Query 6 - Average Quantity":
    """
    SELECT
        AVG(CAST(Quantity AS FLOAT)) AS Average_Quantity
    FROM Food_Listings
    """,

    "Query 7 - Top Providers":
    """
    SELECT TOP 10
        p.Name,
        SUM(f.Quantity) AS Total_Quantity
    FROM Providers p
    JOIN Food_Listings f
        ON p.Provider_ID = f.Provider_ID
    GROUP BY p.Name
    ORDER BY Total_Quantity DESC
    """,

    "Query 8 - Claim Status":
    """
    SELECT
        Status,
        COUNT(*) AS Total_Claims
    FROM Claims
    GROUP BY Status
    """,

    "Query 9 - Top Provider Cities":
    """
    SELECT TOP 10
        City,
        COUNT(*) AS Provider_Count
    FROM Providers
    GROUP BY City
    ORDER BY Provider_Count DESC
    """,

    "Query 10 - Top Receiver Cities":
    """
    SELECT TOP 10
        City,
        COUNT(*) AS Receiver_Count
    FROM Receivers
    GROUP BY City
    ORDER BY Receiver_Count DESC
    """,

    "Query 11 - Top Cities by Food Listings":
    """
    SELECT TOP 10
        Location,
        COUNT(*) AS Food_Listing_Count
    FROM Food_Listings
    GROUP BY Location
    ORDER BY Food_Listing_Count DESC
    """,

    "Query 12 - Quantity by Provider Type":
    """
    SELECT
        Provider_Type,
        SUM(Quantity) AS Total_Quantity
    FROM Food_Listings
    GROUP BY Provider_Type
    ORDER BY Total_Quantity DESC
    """,

    "Query 13 - Avg Quantity by Food Type":
    """
    SELECT
        Food_Type,
        AVG(CAST(Quantity AS FLOAT)) AS Average_Quantity
    FROM Food_Listings
    GROUP BY Food_Type
    ORDER BY Average_Quantity DESC
    """,

    "Query 14 - Avg Quantity by Meal Type":
    """
    SELECT
        Meal_Type,
        AVG(CAST(Quantity AS FLOAT)) AS Average_Quantity
    FROM Food_Listings
    GROUP BY Meal_Type
    ORDER BY Average_Quantity DESC
    """,

    "Query 15 - Food Type Most Claimed":
    """
    SELECT
        f.Food_Type,
        COUNT(*) AS Total_Claims
    FROM Claims c
    JOIN Food_Listings f
        ON c.Food_ID = f.Food_ID
    GROUP BY f.Food_Type
    ORDER BY Total_Claims DESC
    """,

    "Query 16 - Meal Type Most Claimed":
    """
    SELECT
        f.Meal_Type,
        COUNT(*) AS Total_Claims
    FROM Claims c
    JOIN Food_Listings f
        ON c.Food_ID = f.Food_ID
    GROUP BY f.Meal_Type
    ORDER BY Total_Claims DESC
    """,

    "Query 17 - Receiver Type Claims":
    """
    SELECT
        r.Type,
        COUNT(*) AS Total_Claims
    FROM Claims c
    JOIN Receivers r
        ON c.Receiver_ID = r.Receiver_ID
    GROUP BY r.Type
    ORDER BY Total_Claims DESC
    """,

    "Query 18 - Claim Success Rate":
    """
    SELECT
        Status,
        COUNT(*) AS Total_Claims
    FROM Claims
    GROUP BY Status
    """,

    "Query 19 - Top Receivers":
    """
    SELECT TOP 10
        r.Name,
        COUNT(*) AS Total_Claims
    FROM Claims c
    JOIN Receivers r
        ON c.Receiver_ID = r.Receiver_ID
    GROUP BY r.Name
    ORDER BY Total_Claims DESC
    """,

    "Query 20 - Provider Performance":
    """
    SELECT TOP 10
        p.Name,
        COUNT(f.Food_ID) AS Total_Listings,
        SUM(f.Quantity) AS Total_Quantity
    FROM Providers p
    JOIN Food_Listings f
        ON p.Provider_ID = f.Provider_ID
    GROUP BY p.Name
    ORDER BY Total_Quantity DESC
    """
}

selected_query = st.selectbox(
    "Select SQL Query",
    list(queries.keys())
)

st.subheader(selected_query)

st.code(
    queries[selected_query],
    language="sql"
)

result_df = pd.read_sql(
    queries[selected_query],
    conn
)

st.dataframe(
    result_df,
    use_container_width=True
)