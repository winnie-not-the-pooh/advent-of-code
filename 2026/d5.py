import numpy as np
import pandas as pd
from itertools import product

def max_digits(func):
    def wrapper(val, *args):

        result = func(val, *args)

        if result > 9999:
            return val

        return result

    return wrapper

@max_digits
def append(val,digit):
    return int(str(val) + str(digit))

@max_digits
def multiply(val, digit):
    return val * digit

@max_digits
def bksp(val):
    return val // 10 # floor division

@max_digits
def replace_digit(val, old, new):
    return int(str(val).replace(str(old), str(new)))

@max_digits
def to_octal(val):
    return int(oct(val)[2:])

@max_digits
def divide(val, divisor):
    return val // divisor

# full input
functions = [
    lambda x: multiply(x, 9),
    lambda x: bksp(x),
    lambda x: replace_digit(x, 1, 9),
    lambda x: append(x, 9),
    lambda x: replace_digit(x, 0, 6),
    lambda x: multiply(x, 8),
    lambda x: append(x, 2),
    lambda x: divide(x, 3),
    lambda x: to_octal(x)
]

# test input
# functions = [
#     lambda x: append(x, 9),
#     lambda x: multiply(x, 9),
#     lambda x: divide(x, 2),
#     lambda x: replace_digit(x, 1, 9),
#     lambda x: bksp(x),
#     lambda x: to_octal(x)
# ]

start = 0

# Store all outputs
results = set()

# # part 1
# for n in range(1, 12):
#     for combo in product(functions, repeat=n):
#         val = start

#         for func in combo:
#             val = func(val)

#         results.add(val)

visited = set()
todo = [start]

while todo:
    val = todo.pop()

    if val in visited:
        continue

    visited.add(val)

    for func in functions:
        result = func(val)

        if result not in visited:
            todo.append(result)

# print("Visited:", sorted(visited))
# print("Number of unique outputs:", len(visited))
print("Sum of unique outputs:", sum(visited))