import pandas as pd
import pyodbc
from sqlalchemy import create_engine
from urllib.parse import quote_plus
providers = pd.read_csv("Data/providers_data.csv")
receivers = pd.read_csv("Data/receivers_data.csv")
food = pd.read_csv("Data/food_listings_data.csv")
claims = pd.read_csv("Data/claims_data.csv")
print("Providers:", providers.shape)
print("Receivers:", receivers.shape)
print("Food Listings:", food.shape)
print("Claims:", claims.shape)
food["Expiry_Date"] = pd.to_datetime(food["Expiry_Date"])
claims["Timestamp"] = pd.to_datetime(claims["Timestamp"])
print(food.dtypes)
print()
print(claims.dtypes)
connection_string = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=RAVALI\\SQLEXPRESS;"
    "DATABASE=FoodWasteDB;"
    "Trusted_Connection=yes;"
)

params = quote_plus(connection_string)

engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={params}"
)
with engine.connect() as conn:
    print("SQLAlchemy Engine Connected Successfully")

print("\nImporting Providers...")
providers.to_sql(
   name="Providers",
   con=engine,
   if_exists="append",
    index=False
)

print("Providers Imported Successfully")

print("\nImporting Receivers...")

receivers.to_sql(
    name="Receivers",
    con=engine,
    if_exists="append",
    index=False
)

print("Receivers Imported Successfully")

print("\nImporting Food Listings...")

food.to_sql(
    name="Food_Listings",
    con=engine,
    if_exists="append",
    index=False
)

print("Food Listings Imported Successfully")

print("\nImporting Claims...")

claims.to_sql(
    name="Claims",
    con=engine,
    if_exists="append",
    index=False
)

print("Claims Imported Successfully")