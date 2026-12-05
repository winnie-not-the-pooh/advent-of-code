import numpy as np
import pandas as pd

with open("input.txt", "r") as f:
    grid = [line.rstrip('\n') for line in f]

height = len(grid)
width = len(grid[0])

nSquares = 0

# # first part
# for r, row in enumerate(grid):
#     for c, char in enumerate(row):
#         if char == '#':
#             for i in range(c+1, width):
#                 if row[i] == '#':
#                     print("Found # at:", r, c, " and corresponding first corner ", i)
#                     lengthSquare = i-c
#                     bottom_r = r + lengthSquare
#                     bottom_c = c + lengthSquare
#                     print("Length, and bottom_r and bottom_c", lengthSquare, bottom_r, bottom_c)
#                     if(bottom_r < height and bottom_c<width and grid[bottom_r][c] == '#' and grid[bottom_r][bottom_c] == '#'):
#                         nSquares = nSquares + 1 


# second part 
for r, row in enumerate(grid):
    for c, char in enumerate(row):
        if char == '#':

            # Search for the second corner in every direction
            for dr in range(-height, height):
                for dc in range(-width, width):

                    if dr == 0 and dc == 0:
                        continue

                    r2 = r + dr
                    c2 = c + dc

                    # Check second corner is in bounds
                    if not (0 <= r2 < height and 0 <= c2 < width):
                        continue

                    if grid[r2][c2] != '#':
                        continue

                    # Rotate the side vector 90 degrees
                    for sign in [1, -1]:
                        r3 = r - sign * dc
                        c3 = c + sign * dr

                        r4 = r2 - sign * dc
                        c4 = c2 + sign * dr

                        # Check all corners are in bounds
                        if (0 <= r3 < height and 0 <= c3 < width and
                            0 <= r4 < height and 0 <= c4 < width):

                            if (grid[r3][c3] == '#' and
                                grid[r4][c4] == '#'):
                                print("Found # at: (", r, c, ") and corners (", r2,c2,")")
                                nSquares += 1

print("Total squares found:", nSquares/8)