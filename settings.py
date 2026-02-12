def get_db_config():
    return {
        "connString": (
            "Driver={ODBC Driver 17 for SQL Server};"
            "Server=localhost\\SQL2022;"
            "Database=Knowledge;"
            "Trusted_Connection=yes;"       # Zamiast Integrated Security=True
            "TrustServerCertificate=yes;"
        ),
        "table": "dbo.Skills",
        "column": "Name"
    }