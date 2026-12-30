from validate_withdrawal import validate_withdrawal
from validate_withdrawal import load_header_contract

header_path = "./config/withdrawal_header.csv"

test_header = load_header_contract(header_path)

def test(file_path, test_header):
    test_result, count = validate_withdrawal(file_path, test_header)
    print(test_result)
    print(count)
    return (test_result, count)

if __name__ == "__main__":
    # test("./data/tests/fixtures/test_invalid.csv", test_header)
    # test("./data/tests/fixtures/test_first_invalid.csv", test_header)
    # test("./data/tests/fixtures/test_last_invalid.csv", test_header)
    # test("./data/tests/fixtures/test_invalid_amount.csv", test_header)
    # 待遷移

    test("./data/tests/fixtures/test_valid.csv", test_header)
    test("./data/tests/fixtures/test_mixed.csv", test_header)
    test("./data/tests/fixtures/test_invalid_time.csv", test_header)
