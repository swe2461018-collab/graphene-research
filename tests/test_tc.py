import pytest
from scripts.calculate_tc import calculate_tc

def test_monolayer_lic6():
    tc = calculate_tc(lam=0.61, omega_cm=277.8, mu=0.115)
    assert abs(tc - 8.1) < 0.2

def test_bulk_lic6():
    tc = calculate_tc(lam=0.33, omega_cm=715.7, mu=0.115)
    assert abs(tc - 0.9) < 0.3

def test_invalid_inputs():
    with pytest.raises(ValueError):
        calculate_tc(lam=-0.1, omega_cm=277.8)
    with pytest.raises(ValueError):
        calculate_tc(lam=0.05, omega_cm=277.8)
