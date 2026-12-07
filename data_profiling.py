import csv

files = [
    "data/raw/synthetic_accounts.csv",
    "data/raw/synthetic_withdrawal.csv",
    "data/raw/synthetic_payments.csv",
    "data/raw/synthetic_audit_log.csv"
]

for item in files:
    with open(
        item,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
    
        reader = csv.DictReader(file)
    
        row_count = 0
        columns = reader.fieldnames
    
        for row in reader:
            row_count += 1
    
    
    print(f"File: {item}")
    print(f"Row Count: {row_count}")
    print(f"Column Count: {len(columns)}")
    print(f"Columns: {columns}")
    print()