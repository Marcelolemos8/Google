import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.grid import Grid
from src.soil import Soil

class TestGrid(unittest.TestCase):
    def test_grid_creation(self):
        grid = Grid(10, 15)
        self.assertEqual(grid.width, 10)
        self.assertEqual(grid.height, 15)

    def test_grid_population(self):
        grid = Grid(5, 5)
        for y in range(grid.height):
            for x in range(grid.width):
                self.assertIsInstance(grid.get_soil(x, y), Soil)

    def test_get_soil(self):
        grid = Grid(3, 3)
        self.assertIsInstance(grid.get_soil(1, 1), Soil)
        self.assertIsNone(grid.get_soil(3, 3))
        self.assertIsNone(grid.get_soil(-1, 0))

if __name__ == '__main__':
    unittest.main()
