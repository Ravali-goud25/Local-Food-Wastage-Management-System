import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection

st.set_page_config(
    page_title="Provider Receiver Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Provider & Receiver Analysis")

conn = get_connection()

# =====================================
# KPI SECTION
# =====================================

provider_count = pd.read_sql(
    "SELECT COUNT(*) AS cnt FROM Providers",
    conn
).iloc[0]["cnt"]

receiver_count = pd.read_sql(
    "SELECT COUNT(*) AS cnt FROM Receivers",
    conn
).iloc[0]["cnt"]

top_provider = "Supermarket"
top_receiver = "NGO"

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
# PROVIDER ANALYSIS
# =====================================

provider_query = """
SELECT
    Type,
    COUNT(*) AS Provider_Count
FROM Providers
GROUP BY Type
ORDER BY Provider_Count DESC
"""

provider_df = pd.read_sql(
    provider_query,
    conn
)

receiver_query = """
SELECT
    Type,
    COUNT(*) AS Receiver_Count
FROM Receivers
GROUP BY Type
ORDER BY Receiver_Count DESC
"""

receiver_df = pd.read_sql(
    receiver_query,
    conn
)

left, right = st.columns(2)

with left:

    st.subheader("Provider Type Distribution")

    fig1 = px.bar(
        provider_df,
        x="Type",
        y="Provider_Count",
        text_auto=True
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    st.subheader("Receiver Type Distribution")

    fig2 = px.bar(
        receiver_df,
        x="Type",
        y="Receiver_Count",
        text_auto=True
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# =====================================
# TOP PROVIDERS
# =====================================

top_provider_query = """
SELECT TOP 10
    p.Name,
    SUM(f.Quantity) AS Total_Quantity
FROM Providers p
JOIN Food_Listings f
    ON p.Provider_ID = f.Provider_ID
GROUP BY p.Name
ORDER BY Total_Quantity DESC
"""

top_provider_df = pd.read_sql(
    top_provider_query,
    conn
)

st.subheader(
    "🏆 Top 10 Providers by Quantity Donated"
)

fig3 = px.bar(
    top_provider_df,
    x="Name",
    y="Total_Quantity",
    text_auto=True
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.dataframe(
    top_provider_df,
    use_container_width=True
)

# =====================================
# DOWNLOAD BUTTON
# =====================================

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
# BUSINESS INSIGHTS
# =====================================

st.subheader("📌 Business Insights")

st.info("""
• Supermarkets are the largest provider category with 262 providers.

• NGOs are the largest receiver category with 274 receivers.

• Miller Inc is the highest contributing provider.

• Food distribution is supported by a balanced mix of provider and receiver categories.
""")