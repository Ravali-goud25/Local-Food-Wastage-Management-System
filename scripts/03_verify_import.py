import pyodbc

conn = pyodbc.connect(
    r"DRIVER={ODBC Driver 17 for SQL Server};"
    r"SERVER=RAVALI\SQLEXPRESS;"
    r"DATABASE=FoodWasteDB;"
    r"Trusted_Connection=yes;"
)

cursor = conn.cursor()

tables = [
    "Providers",
    "Receivers",
    "Food_Listings",
    "Claims"
]

print("Row Count Verification")
print("-" * 40)

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count}")

cursor.close()
conn.close()

print("\nVerification Completed Successfully")