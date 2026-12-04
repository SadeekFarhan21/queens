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
puzzle[x] = puzzle[x][:y] + 'Q' + puzzle[x][y+1:]
print(puzzle[x][y])
puzzle[x] = puzzle[x][:y] + 'Q' + puzzle[x][y+1:]
print(puzzle[x][y])


## so we know hwo to check 
def valid_checker(puzzle):
    ## now there are like three rules, same rows, same colums and same color can't have a queen
    queens = []
    for r, row in enumerate(puzzle):
        for c, cell in enumerate(row):
            if puzzle[r][c] == 'Q':
                queens.append((r, c))
    
    rows = []
    cols = []
    colors = []

    for r, c in queens:
        color = puzzle[r][c]
        if r in rows or c in cols or color in colors:
            return False
        rows.append(r)
        cols.append(c)
        colors.append(color)

    for i in range(len(queens)):
        if j in range(i + 1, len(queens)):
            r1, c1 = queens[i]
            r2, c2 = queens[j]
            if abs(r1 - r2) <= 1 and abs(c1 - c2) <= 1:
                return False
    return True
    print(queens)

    
    return True
    
valid_checker(puzzle)