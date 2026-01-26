import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.fluid_mechanics import calculate_reynolds_number

class TestFluidMechanics(unittest.TestCase):
    def test_calculate_reynolds_number_kinematic(self):
        # Re = v * L / nu
        v = 10
        L = 2
        nu = 0.5
        expected = (10 * 2) / 0.5 # 40.0
        self.assertEqual(calculate_reynolds_number(velocity=v, characteristic_length=L, kinematic_viscosity=nu), expected)

    def test_calculate_reynolds_number_dynamic(self):
        # Re = rho * v * L / mu
        rho = 1000
        v = 2
        L = 0.5
        mu = 0.001
        expected = (1000 * 2 * 0.5) / 0.001 # 1,000,000.0
        self.assertEqual(calculate_reynolds_number(velocity=v, characteristic_length=L, fluid_density=rho, dynamic_viscosity=mu), expected)

    def test_missing_parameters(self):
        with self.assertRaises(ValueError):
            calculate_reynolds_number(velocity=10, characteristic_length=2)

        with self.assertRaises(ValueError):
            calculate_reynolds_number(velocity=10, characteristic_length=2, fluid_density=1000) # Missing dynamic_viscosity

    def test_zero_viscosity(self):
        with self.assertRaises(ValueError):
            calculate_reynolds_number(velocity=10, characteristic_length=2, kinematic_viscosity=0)

        with self.assertRaises(ValueError):
            calculate_reynolds_number(velocity=10, characteristic_length=2, fluid_density=1000, dynamic_viscosity=0)

if __name__ == '__main__':
    unittest.main()
