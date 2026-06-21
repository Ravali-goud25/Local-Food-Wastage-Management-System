import pandas as pd
import streamlit as st

@st.cache_data
def load_data():

    providers = pd.read_csv(
        "../Data/providers_data.csv"
    )

    receivers = pd.read_csv(
        "../Data/receivers_data.csv"
    )

    food = pd.read_csv(
        "../Data/food_listings_data.csv"
    )

    claims = pd.read_csv(
        "../Data/claims_data.csv"
    )

    return providers, receivers, food, claims

providers, receivers, food, claims = load_data()