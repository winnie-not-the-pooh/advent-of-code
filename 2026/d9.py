import numpy as np
import pandas as pd

def check_F(data, r, c):
    return (r + 1 < data.shape[0] and
            c + 1 < data.shape[1] and
            data[r+1, c] != "#" and
            data[r, c+1] != "#")


def check_7(data, r, c):
    return (r + 1 < data.shape[0] and
            c - 1 >= 0 and
            data[r+1, c] != "#" and
            data[r, c-1] != "#")


def check_L(data, r, c):
    return (r - 1 >= 0 and
            c + 1 < data.shape[1] and
            data[r-1, c] != "#" and
            data[r, c+1] != "#")


def check_J(data, r, c):
    return (r - 1 >= 0 and
            c - 1 >= 0 and
            data[r-1, c] != "#" and
            data[r, c-1] != "#")

with open("input_test.txt", "r") as file:
    data = np.array([list(line.strip()) for line in file])