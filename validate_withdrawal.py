import csv
import decimal
import datetime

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
            return (False, None)

        if len(header) != len(expected_header):
            print(f"Invalid input file: Expected {len(expected_header)}, got {len(header)}")
            return (False, None)

        if header != expected_header:
            print("Invalid input file: Header mismatch")
            return (False, None)

        withdrawal_id_index = header.index("withdrawal_id")
        status_index = header.index("status")
        apply_status_index = header.index("apply_status")
        apply_amount_index = header.index("apply_amount")
        wd_application_time_index = header.index("wd_application_time")
        wd_operation_time_index = header.index("wd_operation_time")

        status_set = {"Completed", "Success", "Ongoing", "Reversed"}

        time_format = "%Y-%m-%d %H:%M:%S"

        count = 0
        invalid_count = 0
        withdrawal_ids = set()

        precision = 12
        scale = 2
        integer_digits = precision - scale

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

                try:
                    new_amount = decimal.Decimal(row[apply_amount_index])

                    if not new_amount.is_finite():
                        errors.append("Invalid apply amount: Non-finite")

                    elif new_amount >= 0:
                        errors.append("Invalid apply amount: Positive or zero")

                    elif abs(new_amount) >= 10 ** integer_digits:
                        errors.append("Invalid apply amount: Overflow")

                    else:
                        rounded_amount = new_amount.quantize(
                            decimal.Decimal(f"1e-{scale}"),
                            rounding=decimal.ROUND_HALF_UP
                        )

                        if abs(rounded_amount) >= 10 ** integer_digits:
                            errors.append("Invalid apply amount: Overflow")

                        elif rounded_amount != new_amount:
                            errors.append("Invalid apply amount: Precision loss")

                except decimal.InvalidOperation:
                    errors.append("Invalid apply amount: Invalid format")

                app_time = row[wd_application_time_index]
                op_time = row[wd_operation_time_index]

                new_app_time = None
                new_op_time = None

                if app_time == "":
                    errors.append("Invalid application time: Empty")

                else:
                    try:
                        new_app_time = datetime.datetime.strptime(app_time, time_format)

                        formatted_app_time = new_app_time.strftime(time_format)

                        if formatted_app_time != app_time:
                            errors.append("Invalid application time format")

                    except ValueError:
                        errors.append("Invalid application time")

                if op_time == "":
                    errors.append("Invalid operation time: Empty")

                else:
                    try:
                        new_op_time = datetime.datetime.strptime(op_time, time_format)

                        formatted_op_time = new_op_time.strftime(time_format)

                        if formatted_op_time != op_time:
                            errors.append("Invalid operation time format")

                    except ValueError:
                        errors.append("Invalid operation time")

                if new_app_time and new_op_time:
                    if new_op_time < new_app_time:
                        errors.append("Invalid time order")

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
            return (False, count)

        print(f"Actual columns: {len(header)}")
        print("Header validation: Passed")
        print(f"Total rows: {count}")
        print(f"Invalid rows: {invalid_count}")

        if invalid_count != 0:
            print("Invalid file: Invalid rows exist")
            return (False, count)

        return (True, count)

if __name__ == "__main__":
    expected_header = load_header_contract(
        "./config/withdrawal_header.csv"
        )

    if expected_header is not None:

        is_valid, count = validate_withdrawal(
            "./data/raw/synthetic_withdrawal.csv",
            expected_header
        )

        if is_valid:
            print("Batch validation passed.")

        else:
            print("Batch validation failed.")
