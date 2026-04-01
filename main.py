from data_generator import generate_platform_transactions, generate_bank_settlements
from reconcile import reconcile_transactions
import json


def main():
    # Step 1: Generate data
    transactions = generate_platform_transactions(20)
    settlements = generate_bank_settlements(transactions)

    # Step 2: Run reconciliation
    result = reconcile_transactions(transactions, settlements)

    # Step 3: Print output nicely
    print("\n===== PLATFORM TRANSACTIONS =====")
    print(json.dumps(transactions, indent=2))

    print("\n===== BANK SETTLEMENTS =====")
    print(json.dumps(settlements, indent=2))

    print("\n===== RECONCILIATION RESULT =====")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()