"""Personal expense analysis utilities."""

def analyze_expenses(expenses):
    """Return (total, category), or None if a negative expense is present."""
    values = list(expenses)

    for amount in values:
        if not isinstance(amount, (int, float)):
            raise TypeError("Every expense must be numeric.")
        if amount < 0:
            return None

    total = sum(values)
    if total < 2000.0:
        category = "Low Spending (High Savings)"
    elif total <= 5000.0:
        category = "Moderate Spending (Balanced)"
    else:
        category = "High Spending (Review Budget)"

    return total, category


if __name__ == "__main__":
    sample = analyze_expenses([450.0, 1200.0, 850.0])
    if sample is None:
        print("[REJECTED] Negative expenses are not allowed.")
    else:
        total, category = sample
        print(f"Total Expense: Rs. {total:.2f} | Category: {category}")
