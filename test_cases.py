from data_generator import generate_platform_transactions, generate_bank_settlements
from reconcile import reconcile_transactions


def test_all_cases():
    print("\nRunning Test Cases...\n")

    transactions = generate_platform_transactions(10)
    settlements = generate_bank_settlements(transactions)

    result = reconcile_transactions(transactions, settlements)

    issues = result["issues"]

    issue_types = [issue["type"] for issue in issues]

    # --- Test 1: Late Settlement ---
    assert "Late Settlement" in issue_types, "❌ Late Settlement not detected"
    print("✅ Late Settlement detected")

    # --- Test 2: Duplicate Entry ---
    assert "Duplicate Entry" in issue_types, "❌ Duplicate Entry not detected"
    print("✅ Duplicate Entry detected")

    # --- Test 3: Orphan Refund ---
    assert "Orphan Refund" in issue_types, "❌ Orphan Refund not detected"
    print("✅ Orphan Refund detected")

    # --- Test 4: Rounding Discrepancy ---
    assert "Rounding Discrepancy" in issue_types, "❌ Rounding issue not detected"
    print("✅ Rounding Discrepancy detected")

    print("\n🎉 All tests passed successfully!")


if __name__ == "__main__":
    test_all_cases()
    