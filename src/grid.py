# This file will define the Grid class.
# It will represent the game board.

import random
from .soil import SOIL_TYPES

class Grid:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[None for _ in range(width)] for _ in range(height)]
        self.populate_grid()

    def populate_grid(self):
        soil_choices = list(SOIL_TYPES.values())
        for y in range(self.height):
            for x in range(self.width):
                self.grid[y][x] = random.choice(soil_choices)

    def get_soil(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return None

    def display(self):
        for y in range(self.height):
            row_str = ""
            for x in range(self.width):
                soil = self.grid[y][x]
                # To keep the grid aligned, we'll use the first letter of the soil name
                row_str += f"[{soil.name[0] if soil else ' '}]"
            print(row_str)
