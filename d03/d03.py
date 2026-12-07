import common.helpers as ch

from itertools import combinations, permutations

file_path = ch.input_path(__file__)
with open(file_path, "r") as file:
    grid =  [list(line) for line in file.read().splitlines()]

rows = len(grid)
width = len(grid[0])

def first(): 
    total = 0

    
    for i, line in enumerate(grid): 
        for j, val in enumerate(line):
            if val == "#":
                diagonal = 1

                while i + diagonal < rows and j + diagonal < width:
                    if grid[i + diagonal][j] == "#" and grid[i][j + diagonal] == "#" and grid[i + diagonal][j + diagonal] == "#":
                        total += 1
                    diagonal += 1

def second():
    total = 0

    corners = set()
    for i, line in enumerate(grid):
        for j, val in enumerate(line):
            if val == "#":
                corners.add((i, j))
    
    for (x1, y1), (x2, y2) in combinations(corners, 2):
        dx, dy =  x2 - x1, y2 - y1

        for rx, ry in [(-dy, dx), (dy, -dx)]:
            p3, p4 = (x1 + rx, y1 + ry),(x2 + rx, y2 + ry)
            if p3 in corners and p4 in corners :
                total += 1

    print(f"solution to part2 is {total//4}")


if __name__ == "__main__":
    first()
    second()