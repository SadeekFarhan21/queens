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
for row in puzzle:
    for colors in row:
        print(colors, end = ' ')
    print()

## now that the board is loaded let's move to the next thing

## clicking on the buttons
x = random.randint(1, len(puzzles))
y = random.randint(1, len(puzzles))

puzzle[x][y] = 'Q'
print(puzzle)
