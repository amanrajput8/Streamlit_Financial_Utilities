"""Electricity billing calculations for the Streamlit dashboard."""

def calculate_electricity_bill(units: float) -> dict:
    """Calculate progressive slab charges and surcharge.

    Slabs:
      - First 100 units: ₹1.50/unit
      - Next 100 units: ₹2.00/unit
      - Units above 200: ₹3.00/unit
    A 10% surcharge is applied when the base bill is greater than ₹500.
    """
    try:
        units = float(units)
    except (TypeError, ValueError):
        raise ValueError("Units must be a valid number.")

    if units < 0:
        raise ValueError("Units cannot be negative.")

    first = min(units, 100.0)
    second = min(max(units - 100.0, 0.0), 100.0)
    third = max(units - 200.0, 0.0)

    charges = [
        {"Slab": "0–100 units", "Units": first, "Rate (₹/unit)": 1.50,
         "Charge (₹)": first * 1.50},
        {"Slab": "101–200 units", "Units": second, "Rate (₹/unit)": 2.00,
         "Charge (₹)": second * 2.00},
        {"Slab": "Above 200 units", "Units": third, "Rate (₹/unit)": 3.00,
         "Charge (₹)": third * 3.00},
    ]
    base_bill = sum(row["Charge (₹)"] for row in charges)
    surcharge = base_bill * 0.10 if base_bill > 500 else 0.0

    return {
        "units": units,
        "slabs": charges,
        "base_bill": base_bill,
        "surcharge": surcharge,
        "final_bill": base_bill + surcharge,
    }
