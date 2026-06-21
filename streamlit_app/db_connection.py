import pyodbc

def get_connection():

    try:
        conn = pyodbc.connect(
            r"DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=RAVALI\SQLEXPRESS;"
            r"DATABASE=FoodWasteDB;"
            r"Trusted_Connection=yes;"
        )

        return conn

    except Exception as e:
        print("Database Connection Error:", e)
        return None