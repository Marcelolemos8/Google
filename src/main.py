# This is the main entry point for the game.
# It will contain the main game loop.

import os
from .game_state import GameState

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    game_state = GameState()

    while True:
        clear_screen()
        print("=========================================")
        print("    Soil Mechanics Tabletop Game")
        print("=========================================")
        game_state.grid.display()
        player = game_state.get_current_player()
        print(f"\nIt's {player.name}'s turn.")

        action = input("What do you want to do? (investigate, quit): ")

        if action == "quit":
            break
        elif action == "investigate":
            try:
                x_str, y_str = input("Enter coordinates to investigate (x, y): ").split(',')
                x, y = int(x_str.strip()), int(y_str.strip())
                soil = game_state.grid.get_soil(x, y)
                if soil:
                    print(f"\n>>> The soil at ({x}, {y}) is {soil.name} with a bearing capacity of {soil.bearing_capacity}.")
                else:
                    print("\n>>> Invalid coordinates.")
                input("\nPress Enter to continue...")
            except ValueError:
                print("\n>>> Invalid input. Please enter coordinates in the format 'x, y'.")
                input("\nPress Enter to continue...")
        else:
            print("\n>>> Unknown action.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
