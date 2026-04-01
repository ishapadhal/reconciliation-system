from collections import Counter
from datetime import datetime


def reconcile_transactions(transactions, settlements):
    txn_map = {txn["transaction_id"]: txn for txn in transactions}
    settlement_map = {}

    issues = []

    # Count duplicates
    settlement_ids = [s["transaction_id"] for s in settlements]
    duplicates = [item for item, count in Counter(settlement_ids).items() if count > 1]

    # Build settlement map
    for s in settlements:
        if s["transaction_id"] not in settlement_map:
            settlement_map[s["transaction_id"]] = []
        settlement_map[s["transaction_id"]].append(s)

    matched = 0

    # --- Match transactions ---
    for txn_id, txn in txn_map.items():
        if txn_id not in settlement_map:
            issues.append({
                "type": "Missing Settlement",
                "transaction_id": txn_id
            })
            continue

        # Take first settlement for simplicity
        settlement = settlement_map[txn_id][0]

        txn_date = datetime.strptime(txn["date"], "%Y-%m-%d")
        settle_date = datetime.strptime(settlement["date"], "%Y-%m-%d")

        # Late settlement
        if txn_date.month != settle_date.month:
            issues.append({
                "type": "Late Settlement",
                "transaction_id": txn_id,
                "txn_date": txn["date"],
                "settlement_date": settlement["date"]
            })

        matched += 1

    # --- Duplicate Detection ---
    for dup in duplicates:
        issues.append({
            "type": "Duplicate Entry",
            "transaction_id": dup
        })

    # --- Refund without original ---
    for s in settlements:
        if s["amount"] < 0 and s["transaction_id"] not in txn_map:
            issues.append({
                "type": "Orphan Refund",
                "transaction_id": s["transaction_id"]
            })

    # --- Rounding Issue ---
    total_txn = sum(t["amount"] for t in transactions)
    total_settlement = sum(s["amount"] for s in settlements)

    if round(total_txn, 2) != round(total_settlement, 2):
        issues.append({
            "type": "Rounding Discrepancy",
            "difference": round(total_txn - total_settlement, 2)
        })

    # --- Summary ---
    result = {
        "summary": {
            "total_transactions": len(transactions),
            "matched": matched,
            "mismatched": len(issues)
        },
        "issues": issues
    }

    return result
