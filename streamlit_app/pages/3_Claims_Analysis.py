import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection

st.set_page_config(
    page_title="Claims Analysis",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Claims Analysis Dashboard")

conn = get_connection()

# =====================================
# CLAIM STATUS DATA
# =====================================

status_query = """
SELECT
    Status,
    COUNT(*) AS Total_Claims
FROM Claims
GROUP BY Status
"""

status_df = pd.read_sql(
    status_query,
    conn
)

total_claims = status_df["Total_Claims"].sum()

completed = status_df[
    status_df["Status"] == "Completed"
]["Total_Claims"].sum()

pending = status_df[
    status_df["Status"] == "Pending"
]["Total_Claims"].sum()

cancelled = status_df[
    status_df["Status"] == "Cancelled"
]["Total_Claims"].sum()

success_rate = round(
    (completed / total_claims) * 100,
    2
)

# =====================================
# KPI CARDS
# =====================================

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric(
        "Total Claims",
        total_claims
    )

with k2:
    st.metric(
        "Completed",
        completed
    )

with k3:
    st.metric(
        "Pending",
        pending
    )

with k4:
    st.metric(
        "Success Rate",
        f"{success_rate}%"
    )

st.divider()

# =====================================
# STATUS CHARTS
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Claim Status Distribution")

    fig1 = px.pie(
        status_df,
        names="Status",
        values="Total_Claims",
        hole=0.4
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    st.subheader("Claim Status Counts")

    fig2 = px.bar(
        status_df,
        x="Status",
        y="Total_Claims",
        text_auto=True
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# =====================================
# FOOD TYPE CLAIMS
# =====================================

food_query = """
SELECT
    f.Food_Type,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Food_Listings f
    ON c.Food_ID = f.Food_ID
GROUP BY f.Food_Type
ORDER BY Total_Claims DESC
"""

food_df = pd.read_sql(
    food_query,
    conn
)

st.subheader("🥗 Most Claimed Food Types")

fig3 = px.bar(
    food_df,
    x="Food_Type",
    y="Total_Claims",
    text_auto=True
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =====================================
# MEAL TYPE CLAIMS
# =====================================

meal_query = """
SELECT
    f.Meal_Type,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Food_Listings f
    ON c.Food_ID = f.Food_ID
GROUP BY f.Meal_Type
ORDER BY Total_Claims DESC
"""

meal_df = pd.read_sql(
    meal_query,
    conn
)

st.subheader("🍽 Most Claimed Meal Types")

fig4 = px.bar(
    meal_df,
    x="Meal_Type",
    y="Total_Claims",
    text_auto=True
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.divider()

# =====================================
# RECEIVER ANALYSIS
# =====================================

receiver_query = """
SELECT
    r.Type,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Receivers r
    ON c.Receiver_ID = r.Receiver_ID
GROUP BY r.Type
ORDER BY Total_Claims DESC
"""

receiver_df = pd.read_sql(
    receiver_query,
    conn
)

st.subheader("🏢 Receiver Category Analysis")

fig5 = px.bar(
    receiver_df,
    x="Type",
    y="Total_Claims",
    text_auto=True
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

st.dataframe(
    receiver_df,
    use_container_width=True
)

# =====================================
# DOWNLOAD REPORT
# =====================================

csv = receiver_df.to_csv(index=False)

st.download_button(
    label="📥 Download Claims Report",
    data=csv,
    file_name="claims_analysis.csv",
    mime="text/csv"
)

st.divider()

# =====================================
# BUSINESS INSIGHTS
# =====================================

st.subheader("📌 Business Insights")

st.info(f"""
• Total Claims Processed: {total_claims}

• Completed Claims: {completed}

• Pending Claims: {pending}

• Cancelled Claims: {cancelled}

• Claim Success Rate: {success_rate}%

• Most Claimed Food Type: Vegetarian

• Most Claimed Meal Type: Breakfast

• NGOs are the most active receiver category.
""")