import pytest
from src.fluid_mechanics import calculate_reynolds_number

def test_reynolds_kinematic():
    # Re = (v * L) / nu
    v = 10.0
    L = 2.0
    nu = 0.5
    expected = (10.0 * 2.0) / 0.5 # 40.0
    assert calculate_reynolds_number(velocity=v, characteristic_length=L, kinematic_viscosity=nu) == expected

def test_reynolds_dynamic():
    # Re = (rho * v * L) / mu
    v = 10.0
    L = 2.0
    rho = 1000.0
    mu = 0.001
    expected = (1000.0 * 10.0 * 2.0) / 0.001 # 20,000,000
    assert calculate_reynolds_number(velocity=v, characteristic_length=L, density=rho, dynamic_viscosity=mu) == expected

def test_missing_parameters():
    with pytest.raises(ValueError, match="Must provide either"):
        calculate_reynolds_number(velocity=10, characteristic_length=2)

def test_missing_density_with_dynamic():
    # If dynamic viscosity is provided but density is missing, it should raise ValueError because both are needed for the dynamic formula
    # However, my implementation checks `if dynamic_viscosity is not None and density is not None`.
    # If density is None, it goes to `else` block which raises ValueError "Must provide either..."
    with pytest.raises(ValueError, match="Must provide either"):
        calculate_reynolds_number(velocity=10, characteristic_length=2, dynamic_viscosity=0.001)

def test_zero_kinematic_viscosity():
    with pytest.raises(ValueError, match="Kinematic viscosity cannot be zero"):
        calculate_reynolds_number(velocity=10, characteristic_length=2, kinematic_viscosity=0)

def test_zero_dynamic_viscosity():
    with pytest.raises(ValueError, match="Dynamic viscosity cannot be zero"):
        calculate_reynolds_number(velocity=10, characteristic_length=2, density=1000, dynamic_viscosity=0)
