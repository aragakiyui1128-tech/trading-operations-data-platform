import psycopg
from getpass import getpass
from validate_withdrawal import load_header_contract, validate_withdrawal

def load_withdrawals(file_path, expected_row_count):

    password = getpass("PostgreSQL password: ")

    with open(
        file_path,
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
                "TRUNCATE TABLE staging.withdrawals"
            )

            with cur.copy(
                "COPY staging.withdrawals FROM STDIN "
                "WITH (FORMAT CSV, HEADER MATCH)"
            ) as copy:

                copy.write(csv_data)

            cur.execute("SELECT COUNT(*) FROM staging.withdrawals")

            actual_row_count = cur.fetchone()[0]

            if actual_row_count != expected_row_count:
                raise ValueError(f"expected: {expected_row_count}, actual: {actual_row_count}")

    return print("copy successful")

if __name__ == "__main__":

    header = load_header_contract("./config/withdrawal_header.csv")

    if not header:
        print("Header loading failed")

    else:
        print("Header loading successfully")

        withdrawal_validation, count = validate_withdrawal("./data/raw/synthetic_withdrawal.csv", header)

        if withdrawal_validation:
            print("Ready to load")

            load_withdrawals("./data/raw/synthetic_withdrawal.csv", count)

        else:
            print("Invalid rows exist, cannot load yet")
