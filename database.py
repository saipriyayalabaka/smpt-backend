import pyodbc

def get_connection():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=(localdb)\MSSQLLocalDB;"
        "DATABASE=SMPT_DB;"
        "Trusted_Connection=yes;"
    )
    return conn
