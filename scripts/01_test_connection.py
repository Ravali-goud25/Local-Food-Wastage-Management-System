import pyodbc

conn = pyodbc.connect(
    r"DRIVER={ODBC Driver 17 for SQL Server};"
    r"SERVER=RAVALI\SQLEXPRESS;"
    r"DATABASE=FoodWasteDB;"
    r"Trusted_Connection=yes;"
)

print("Connection Successful")

conn.close()