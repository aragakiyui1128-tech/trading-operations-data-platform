from load_withdrawals import load_withdrawals
from validate_withdrawal import load_header_contract

if __name__ == "__main__":

    header = load_header_contract("./config/withdrawal_header.csv")

    load_withdrawals("./data/tests/fixtures/test_header_mismatch.csv", 1, header)