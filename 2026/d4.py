import numpy as np
import pandas as pd

lines = []

def count_qs(line):
    n = len(line)

    if ((line.count('?') >= n - 1) or len(set(line))==1):
        return 1
    for length in range(1, n + 1):
        valid = True

        for i in range(n):
            for j in range(i + length, n, length):
                a = line[i]
                b = line[j]

                if a != '?' and b != '?' and a != b:
                    valid = False
                    break

            if not valid:
                break

        if valid:
            return length
    return n

nInstructions = 0

#part1
# with open("input.txt", "r") as file:
#     for line in file:
#         lines.append(line.strip())

# for line in lines:
#     print(line)
#     nInstructions = nInstructions + count_qs(line)

#part 2
with open("input.txt", "r") as file:
    long_line = ''.join(line.strip() for line in file)

nInstructions=count_qs(long_line)
print("Total instructions:", nInstructions)