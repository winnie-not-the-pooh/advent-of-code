import re
import numpy as np
from math import isqrt

with open("input.txt", "r") as file:
    data = {}

    for line in file:
        key, value = line.strip().split(":")
        data[key.strip()] = value.strip()

seed = data["Seed"]
password_start = int(data["Password start"])
password_length = int(data["Password length"])
password_start = password_start + 100000000000000
N = 1
password = seed
print("password start: ", password_start)
print("password length: ", password_length)

# part 1
# while len(password) < (password_start + password_length):
#     letters = password[N-1:N-1+N]
#     password += letters[::-1]
#     print("Step", N, ", current length: ", len(password))
#     # print("Step", N, ":", password)
#     N += 1

# print("Final password: ", password[password_start-1:password_start+password_length-1])

def get_char(index):
    while index >= len(seed):

        k = index - len(seed)

        N = (isqrt(8 * k + 1) + 1) // 2

        old_length = len(seed) + (N - 1) * N // 2

        offset = index - old_length

        index = 2 * N - 2 - offset

    return seed[index]


password = ""

for i in range(password_start - 1, password_start + password_length - 1):
    password += get_char(i)

print("Final password:", password)