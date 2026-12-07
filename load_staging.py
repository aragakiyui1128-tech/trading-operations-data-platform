import psycopg
from getpass import getpass

password = getpass("PostgreSQL password: ")

with open(
    "data/raw/synthetic_accounts.csv",
    "r",
    newline="",
    encoding="utf-8-sig"
) as file:
    csv_data = file.read()

with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="trading_ops_dev",
    user="postgres",
    password=password
) as conn:
    
    with conn.cursor() as cur:
        
        cur.execute(
            "TRUNCATE TABLE staging.accounts"
        )
        
        with cur.copy(
                "COPY staging.accounts FROM STDIN "
                "WITH (FORMAT CSV, HEADER MATCH)"
        ) as copy:
            
            copy.write(csv_data)
    
print("copy successful!")