import csv

def load_header_contract(file_path):

    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as header_file:

        header_reader = csv.reader(header_file)

        expected_header = next(header_reader, None)
        second_row = next(header_reader, None)

        if expected_header is None or expected_header == []:
            print("Invalid: header contract is empty.")
            return None

        if second_row is not None:
            print("Invalid: more than 1 row")
            return None

        return expected_header

def validate_withdrawal(file_path, expected_header):

    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as input_file:

        input_reader = csv.reader(input_file)

        header = next(input_reader, None)

        if not header:
            print("Invalid input file: Empty header")
            return False

        if len(header) != len(expected_header):
            print(f"Invalid input file: Expected {len(expected_header)}, got {len(header)}")
            return False

        if header != expected_header:
            print("Invalid input file: Header mismatch")
            return False

        withdrawal_id_index = header.index("withdrawal_id")
        status_index = header.index("status")
        apply_status_index = header.index("apply_status")

        status_set = {"Completed", "Success", "Ongoing", "Reversed"}

        count = 0
        invalid_count = 0
        withdrawal_ids = set()

        withdrawal_id = ""

        error_records = []

        for row in input_reader:

            count += 1

            errors = []

            if len(row) != len(header):
                errors.append("Invalid column count")
                withdrawal_id = None

            else:
                withdrawal_id = row[withdrawal_id_index]

                if withdrawal_id == "":
                    errors.append("Missing ID")

                else:
                    is_duplicate = withdrawal_id in withdrawal_ids

                    withdrawal_ids.add(withdrawal_id)

                    if is_duplicate:
                        errors.append("Duplicate ID")

                if row[status_index] not in status_set:
                    errors.append("Invalid status")

                if row[apply_status_index] not in status_set:
                    errors.append("Invalid apply_status")

            if errors:
                invalid_count += 1

                error_records.append([
                    count,
                    withdrawal_id,
                    errors
                ])

        print(error_records)

        if count == 0:
            print("Invalid file: Only header, no data")
            return False

        print(f"Actual columns: {len(header)}")
        print("Header validation: Passed")
        print(f"Total rows: {count}")
        print(f"Invalid rows: {invalid_count}")

        if invalid_count != 0:
            print("Invalid file: Invalid rows exist")
            return False

        return True

if __name__ == "__main__":
    expected_header = load_header_contract(
        "./config/withdrawal_header.csv"
        )

    if expected_header is not None:

        is_valid = validate_withdrawal(
            "./data/raw/synthetic_withdrawal.csv",
            expected_header
        )

        if is_valid:
            print("Batch validation passed.")

        else:
            print("Batch validation failed.")
