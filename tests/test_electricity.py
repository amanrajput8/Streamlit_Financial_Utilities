import pytest
from electricity import calculate_electricity_bill

@pytest.mark.parametrize(
    "units, expected_base",
    [(0, 0), (100, 150), (101, 152), (200, 350), (201, 353), (150, 250)],
)
def test_slab_boundaries(units, expected_base):
    assert calculate_electricity_bill(units)["base_bill"] == pytest.approx(expected_base)

def test_surcharge_applies_above_500():
    result = calculate_electricity_bill(251)
    assert result["base_bill"] == pytest.approx(503)
    assert result["surcharge"] == pytest.approx(50.3)
    assert result["final_bill"] == pytest.approx(553.3)

def test_no_surcharge_at_500_or_less():
    result = calculate_electricity_bill(250)
    assert result["base_bill"] == pytest.approx(500)
    assert result["surcharge"] == 0

def test_negative_units_rejected():
    with pytest.raises(ValueError):
        calculate_electricity_bill(-50)
