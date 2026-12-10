import re
import numpy as np

with open("input.txt", "r") as file:
    data = {}

    for line in file:
        key, value = line.strip().split(":")
        data[key.strip()] = value.strip()

seed = data["Seed"]
password_start = int(data["Password start"])
password_length = int(data["Password length"])

N = 1
password = seed
while len(password) < (password_start + password_length):
    letters = password[N-1:N-1+N]
    password += letters[::-1]
    print("Step", N, ":", password)
    N += 1

print("Final password: ", password[password_start-1:password_start+password_length-1])