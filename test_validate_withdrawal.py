from validate_withdrawal import validate_withdrawal

test_header = [
    "withdrawal_id",
    "status",
    "apply_status",
    "apply_amount"
]

def test(file_path, test_header):
    test_result = validate_withdrawal(file_path, test_header)
    print(test_result)
    return test_result

if __name__ == "__main__":
    test("./data/tests/fixtures/test_invalid.csv", test_header)
    test("./data/tests/fixtures/test_first_invalid.csv", test_header)
    test("./data/tests/fixtures/test_last_invalid.csv", test_header)
    test("./data/tests/fixtures/test_invalid_amount.csv", test_header)