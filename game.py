import json
import random

PUZZLE_FILE = 'crowns-puzzles.json'


## this is the main logic of the game
def load_puzzles(path=PUZZLE_FILE):
    with open(path, 'r') as f:
        return json.load(f)


def random_regions(puzzles):
    ## the regions never change, queens are kept separately so we don't lose the colors
    puzzle = random.choice(puzzles)
    return puzzle['regions']


## there are four rules: no two queens share a row, a column, a color, or touch (even diagonally)
def valid_checker(regions, queens):
    rows = []
    cols = []
    colors = []
    for r, c in queens:
        color = regions[r][c]
        if r in rows or c in cols or color in colors:
            return False
        rows.append(r)
        cols.append(c)
        colors.append(color)

    for i in range(len(queens)):
        for j in range(i + 1, len(queens)):
            r1, c1 = queens[i]
            r2, c2 = queens[j]
            if abs(r1 - r2) <= 1 and abs(c1 - c2) <= 1:
                return False
    return True


## solved means one queen per row (6 on a 6x6) and no rule broken
def is_solved(regions, queens):
    return len(queens) == len(regions) and valid_checker(regions, queens)


if __name__ == '__main__':
    regions = random_regions(load_puzzles())
    for row in regions:
        print(row)

    x = random.randint(0, len(regions) - 1)
    y = random.randint(0, len(regions) - 1)
    queens = [(x, y)]
    print('queens:', queens, 'valid:', valid_checker(regions, queens))
