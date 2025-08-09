# This file will define the GameState class.
# It will keep track of the current state of the game.

from .grid import Grid
from .player import Player

class GameState:
    def __init__(self):
        self.grid = Grid(10, 10) # Create a 10x10 grid
        self.players = [Player("Player 1")]
        self.current_player_index = 0

    def get_current_player(self):
        return self.players[self.current_player_index]
