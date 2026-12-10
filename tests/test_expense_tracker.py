import pytest
from expense_tracker import analyze_expenses

def test_moderate_spending_example():
    assert analyze_expenses([450, 1200, 850]) == (
        2500, "Moderate Spending (Balanced)"
    )

def test_low_spending_example():
    assert analyze_expenses([500, 300]) == (
        800, "Low Spending (High Savings)"
    )

def test_high_spending():
    assert analyze_expenses([3000, 2500]) == (
        5500, "High Spending (Review Budget)"
    )

def test_negative_expense_rejected():
    assert analyze_expenses([500, -150]) is None

def test_non_numeric_expense_rejected():
    with pytest.raises(TypeError):
        analyze_expenses([100, "abc"])
