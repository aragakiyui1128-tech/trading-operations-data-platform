import csv

with open(
    "data/raw/synthetic_accounts.csv",
    "r",
    newline="",
    encoding="utf-8-sig"
) as file:
    
    reader = csv.DictReader(file)
    
    row_count = 0
    miss_pk = 0
    unique_pk = 0
    duplicate_pk = 0
    ac_ids = []
    
    for account in reader:
        
        ac_id = account["account_id"]
        
        row_count += 1
        
        if (
            ac_id is None
            or ac_id.strip() == ""
        ):
            miss_pk += 1
        else:
            if ac_id in ac_ids:
                duplicate_pk += 1
            else:
                unique_pk += 1
                ac_ids.append(ac_id)
    
    print("File: synthetic_accounts.csv")
    print(f"Row Count: {row_count}")
    print(f"Missing PK: {miss_pk}")
    print(f"Unique PK Count: {unique_pk}")
    print(f"Duplicate PK: {duplicate_pk}")