import csv
from validate_withdrawal import load_header_contract

def generate_fixture(file_path, header, valid_row, cases):

    rows = []

    for case in cases:

        row = valid_row.copy()

        row.update(case)

        rows.append(row)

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

cases = [
        {},
        {"withdrawal_id": "W002", "apply_amount": "100.00"},
        {"withdrawal_id": "W003", "status": "Failed"},
        {"withdrawal_id": "W004", "wd_operation_time": "2026-01-01 09:00:00"}
    ]

time_cases = [
    {},
    {"withdrawal_id": "W002", "wd_application_time": ""},
    {"withdrawal_id": "W003", "wd_operation_time": ""},
    {"withdrawal_id": "W004", "wd_application_time": "", "wd_operation_time": ""},
    {"withdrawal_id": "W005", "wd_application_time": "2026-02-29 00:00:00"},
    {"withdrawal_id": "W006", "wd_operation_time": "2026-1-1 11:00:00"},
    {"withdrawal_id": "W007", "wd_operation_time": "2026-01-01 25:00:00"},
    {"withdrawal_id": "W008", "wd_operation_time": "2026-01-01 09:00:00"},
    {"withdrawal_id": "W009", "wd_operation_time": "2026-01-1 09:00:00"},
    {"withdrawal_id": "W010", "wd_operation_time": "2026-01-01 10:00:00"},
    {"withdrawal_id": "W011", "wd_operation_time": "2026/01/01 10:00:00"}
]

generate_fixture("./data/tests/fixtures/test_valid.csv", header, valid_row, [{}])
generate_fixture("./data/tests/fixtures/test_mixed.csv", header, valid_row, cases)
generate_fixture("./data/tests/fixtures/test_invalid_time.csv", header, valid_row, time_cases)