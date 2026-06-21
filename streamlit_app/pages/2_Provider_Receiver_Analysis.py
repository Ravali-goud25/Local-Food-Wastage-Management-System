import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import providers, receivers, food

st.set_page_config(
    page_title="Provider Receiver Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Provider & Receiver Analysis")

# =====================================
# KPI SECTION
# =====================================

provider_count = len(providers)
receiver_count = len(receivers)

top_provider = (
    providers["Type"]
    .value_counts()
    .idxmax()
)

top_receiver = (
    receivers["Type"]
    .value_counts()
    .idxmax()
)

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric("Providers", provider_count)

with k2:
    st.metric("Receivers", receiver_count)

with k3:
    st.metric("Top Provider Type", top_provider)

with k4:
    st.metric("Top Receiver Type", top_receiver)

st.divider()

# =====================================
# PROVIDER DISTRIBUTION
# =====================================

provider_df = (
    providers["Type"]
    .value_counts()
    .reset_index()
)

provider_df.columns = [
    "Type",
    "Provider_Count"
]

receiver_df = (
    receivers["Type"]
    .value_counts()
    .reset_index()
)

receiver_df.columns = [
    "Type",
    "Receiver_Count"
]

left, right = st.columns(2)

with left:

    st.subheader("🏢 Provider Type Distribution")

    fig1 = px.bar(
        provider_df,
        x="Type",
        y="Provider_Count",
        text_auto=True,
        color="Provider_Count"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    st.subheader("🤝 Receiver Type Distribution")

    fig2 = px.bar(
        receiver_df,
        x="Type",
        y="Receiver_Count",
        text_auto=True,
        color="Receiver_Count"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# =====================================
# TOP PROVIDERS
# =====================================

top_provider_df = (
    food.groupby("Provider_ID")["Quantity"]
    .sum()
    .reset_index()
)

top_provider_df = top_provider_df.merge(
    providers[["Provider_ID", "Name"]],
    on="Provider_ID"
)

top_provider_df = (
    top_provider_df[
        ["Name", "Quantity"]
    ]
    .sort_values(
        by="Quantity",
        ascending=False
    )
    .head(10)
)

top_provider_df.columns = [
    "Name",
    "Total_Quantity"
]

st.subheader(
    "🏆 Top 10 Providers by Quantity Donated"
)

fig3 = px.bar(
    top_provider_df,
    x="Name",
    y="Total_Quantity",
    text_auto=True,
    color="Total_Quantity"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.dataframe(
    top_provider_df,
    use_container_width=True,
    height=350
)

csv = top_provider_df.to_csv(
    index=False
)

st.download_button(
    label="📥 Download Provider Report",
    data=csv,
    file_name="top_providers.csv",
    mime="text/csv"
)

st.divider()

# =====================================
# INSIGHTS
# =====================================

st.subheader("📌 Business Insights")

st.success(
    f"""
    • Largest Provider Category: {top_provider}

    • Largest Receiver Category: {top_receiver}

    • Highest Contributing Provider:
      {top_provider_df.iloc[0]['Name']}

    • Total Providers:
      {provider_count}

    • Total Receivers:
      {receiver_count}
    """
)