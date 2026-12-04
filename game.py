import json
import random
from pprint import pprint
import tkinter as tk

with open('crowns-puzzles.json', 'r') as f:
    puzzles = json.load(f)

## this is the main logic of the game
puzzle_number = random.randint(1, len(puzzles))
puzzle = puzzles[puzzle_number - 1]
puzzle = puzzle['regions']
## now that the board is loaded let's move to the next thing

## clicking on the buttons and changing the colors of that one

x = random.randint(0, len(puzzle) - 1)
y = random.randint(0, len(puzzle) - 1)

print(puzzle[x][y])
puzzle[x] = puzzle[x].replace(puzzle[x][y], 'X')
print(puzzle[x][y])
puzzle[x] = puzzle[x].replace(puzzle[x][y], 'Q')
print(puzzle[x][y])