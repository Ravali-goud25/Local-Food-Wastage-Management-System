import pandas as pd
import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Data"

@st.cache_data
def load_data():

    providers = pd.read_csv(
        DATA_DIR / "providers_data.csv"
    )

    receivers = pd.read_csv(
        DATA_DIR / "receivers_data.csv"
    )

    food = pd.read_csv(
        DATA_DIR / "food_listings_data.csv"
    )

    claims = pd.read_csv(
        DATA_DIR / "claims_data.csv"
    )

    return providers, receivers, food, claims

providers, receivers, food, claims = load_data()