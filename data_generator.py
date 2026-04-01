import random
from datetime import datetime, timedelta

def generate_platform_transactions(n=20):
    transactions = []
    base_date = datetime(2024, 1, 25)

    for i in range(n):
        txn = {
            "transaction_id": f"T{i+1}",
            "amount": round(random.uniform(100, 1000), 2),
            "date": (base_date + timedelta(days=i % 5)).strftime("%Y-%m-%d")
        }
        transactions.append(txn)

    return transactions


def generate_bank_settlements(transactions):
    settlements = []

    for txn in transactions:
        settlement_date = datetime.strptime(txn["date"], "%Y-%m-%d") + timedelta(days=random.randint(0, 2))

        settlements.append({
            "transaction_id": txn["transaction_id"],
            "amount": txn["amount"],
            "date": settlement_date.strftime("%Y-%m-%d")
        })

    # --- Inject Issues ---

    # 1. Late Settlement (next month)
    late_txn = transactions[0]
    settlements[0]["date"] = "2024-02-01"

    # 2. Rounding Issue
    settlements[1]["amount"] = round(settlements[1]["amount"] - 0.01, 2)

    # 3. Duplicate Entry
    settlements.append(settlements[2].copy())

    # 4. Refund without original
    settlements.append({
        "transaction_id": "R1",
        "amount": -50.00,
        "date": "2024-01-31"
    })

    return settlements