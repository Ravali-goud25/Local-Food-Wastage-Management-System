import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import food, claims, receivers

st.set_page_config(
    page_title="Claims Analysis",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Claims Analysis Dashboard")

# =====================================
# CLAIM STATUS ANALYSIS
# =====================================

status_df = (
    claims["Status"]
    .value_counts()
    .reset_index()
)

status_df.columns = [
    "Status",
    "Total_Claims"
]

total_claims = len(claims)

completed = (
    claims["Status"] == "Completed"
).sum()

pending = (
    claims["Status"] == "Pending"
).sum()

cancelled = (
    claims["Status"] == "Cancelled"
).sum()

success_rate = round(
    completed / total_claims * 100,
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
# STATUS VISUALIZATION
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("🥧 Claim Status Distribution")

    fig1 = px.pie(
        status_df,
        names="Status",
        values="Total_Claims",
        hole=0.5
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    st.subheader("📊 Claim Status Counts")

    fig2 = px.bar(
        status_df,
        x="Status",
        y="Total_Claims",
        text_auto=True,
        color="Total_Claims"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# =====================================
# FOOD TYPE CLAIMS
# =====================================

food_claims = claims.merge(
    food[["Food_ID", "Food_Type"]],
    on="Food_ID"
)

food_df = (
    food_claims.groupby("Food_Type")
    .size()
    .reset_index(name="Total_Claims")
    .sort_values(
        by="Total_Claims",
        ascending=False
    )
)

st.subheader("🥗 Most Claimed Food Types")

fig3 = px.bar(
    food_df,
    x="Food_Type",
    y="Total_Claims",
    text_auto=True,
    color="Total_Claims"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =====================================
# MEAL TYPE CLAIMS
# =====================================

meal_claims = claims.merge(
    food[["Food_ID", "Meal_Type"]],
    on="Food_ID"
)

meal_df = (
    meal_claims.groupby("Meal_Type")
    .size()
    .reset_index(name="Total_Claims")
    .sort_values(
        by="Total_Claims",
        ascending=False
    )
)

st.subheader("🍽 Most Claimed Meal Types")

fig4 = px.bar(
    meal_df,
    x="Meal_Type",
    y="Total_Claims",
    text_auto=True,
    color="Total_Claims"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.divider()

# =====================================
# RECEIVER ANALYSIS
# =====================================

receiver_claims = claims.merge(
    receivers[["Receiver_ID", "Type"]],
    on="Receiver_ID"
)

receiver_df = (
    receiver_claims.groupby("Type")
    .size()
    .reset_index(name="Total_Claims")
    .sort_values(
        by="Total_Claims",
        ascending=False
    )
)

st.subheader("🏢 Receiver Category Analysis")

fig5 = px.bar(
    receiver_df,
    x="Type",
    y="Total_Claims",
    text_auto=True,
    color="Total_Claims"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

st.dataframe(
    receiver_df,
    use_container_width=True,
    height=300
)

csv = receiver_df.to_csv(
    index=False
)

st.download_button(
    "📥 Download Claims Report",
    csv,
    file_name="claims_analysis.csv",
    mime="text/csv"
)

st.divider()

# =====================================
# BUSINESS INSIGHTS
# =====================================

most_food = food_df.iloc[0]["Food_Type"]
most_meal = meal_df.iloc[0]["Meal_Type"]
top_receiver = receiver_df.iloc[0]["Type"]

st.subheader("📌 Business Insights")

st.success(f"""
• Total Claims Processed: {total_claims}

• Completed Claims: {completed}

• Pending Claims: {pending}

• Cancelled Claims: {cancelled}

• Claim Success Rate: {success_rate}%

• Most Claimed Food Type: {most_food}

• Most Claimed Meal Type: {most_meal}

• Most Active Receiver Category: {top_receiver}
""")