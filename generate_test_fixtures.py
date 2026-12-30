import csv
from validate_withdrawal import load_header_contract

def generate_rows(valid_row, cases):

    rows = []

    for index, case in enumerate(cases, start=1):

        row = valid_row.copy()

        row["withdrawal_id"] = f"W{index:03d}"

        row.update(case)

        rows.append(row)

    return rows

def write_fixture(file_path, header, rows):

    with open(
        file_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=header)

        writer.writeheader()
        writer.writerows(rows)

header_path = "./config/withdrawal_header.csv"

header = load_header_contract(header_path)

valid_row = {
        "withdrawal_id": "W001",
        "status": "Completed",
        "apply_status": "Completed",
        "apply_amount": "-100.00",
        "wd_application_time": "2026-01-01 10:00:00",
        "wd_operation_time": "2026-01-01 11:00:00"
    }

test_invalid_amount_cases = [
        {"apply_amount": "-100.50"},
        {"apply_amount": "0"},
        {"apply_amount": "NaN"},
        {"apply_amount": "Infinity"},
        {"apply_amount": "-Infinity"},
        {"apply_amount": "abc"},
        {"apply_amount": ""},
        {"apply_amount": "100.5"},
        {"apply_amount": "-9999999999.99"},
        {"apply_amount": "-9999999999.995"},
        {"apply_amount": "-100.501"},
        {"apply_amount": "-100.5000"},
        {"apply_amount": "-1E+100"},
    ]

rows_invalid_amount_cases = generate_rows(valid_row, test_invalid_amount_cases)
write_fixture("./data/tests/fixtures/test_invalid_amount_v2.csv", header, rows_invalid_amount_cases)
