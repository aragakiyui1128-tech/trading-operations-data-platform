import psycopg
from getpass import getpass
from validate_withdrawal import load_header_contract, validate_withdrawal

def load_withdrawals(file_path, expected_row_count, header):

    password = getpass("PostgreSQL password: ")

    target_database = "trading_ops_dev"

    identifiers = []

    for column in header:
        identifier = psycopg.sql.Identifier(column)
        identifiers.append(identifier)

    column_list = psycopg.sql.SQL(", ").join(identifiers)

    check_database_query = """
        SELECT
            current_database()
    """

    truncate_query = """
        TRUNCATE TABLE staging.withdrawals
    """

    copy_query = psycopg.sql.SQL("""
        COPY staging.withdrawals (
            {}
        )
        FROM STDIN
        WITH (FORMAT CSV, HEADER MATCH)
    """).format(column_list)

    count_check_query = """
        SELECT COUNT(*)
        FROM staging.withdrawals
    """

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
        user="withdrawal_loader",
        password=password
    ) as conn:

        with conn.cursor() as cur:

            cur.execute(check_database_query)

            current_database = cur.fetchone()[0]

            if current_database != target_database:
                raise ValueError(f"Database mismatch: expected {target_database}, got {current_database}")

            cur.execute(truncate_query)

            with cur.copy(copy_query) as copy:

                copy.write(csv_data)

            cur.execute(count_check_query)

            actual_row_count = cur.fetchone()[0]

            if actual_row_count != expected_row_count:
                raise ValueError(f"Row count mismatch: expected {expected_row_count}, got {actual_row_count}")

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

            load_withdrawals("./data/raw/synthetic_withdrawal.csv", count, header)

        else:
            print("Invalid rows exist, cannot load yet")
