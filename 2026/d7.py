import numpy as np
import pandas as pd
import re

data = []

with open("input.txt", "r") as file:
    for line in file:
        line = line.strip()

        # Format 1: string is at number, number
        match = re.match(r"(.+?) is at (-?\d+),\s*(-?\d+)", line)

        if match:
            name, x, y = match.groups()
            data.append({
                "type": "at",
                "name": name,
                "x": int(x),
                "y": int(y)
            })
            continue

        # Format 2: string is +/- number, +/- number from string
        match = re.match(r"(.+?) is ([+-]\d+),\s*([+-]\d+) from (.+)", line)

        if match:
            name, dx, dy, reference = match.groups()
            data.append({
                "type": "from",
                "name": name,
                "dx": int(dx),
                "dy": int(dy),
                "reference": reference
            })
            continue

        # Format 3: string is between string and string
        match = re.match(r"(.+?) is between (.+?) and (.+)", line)

        if match:
            name, first, second = match.groups()
            data.append({
                "type": "between",
                "name": name,
                "first": first,
                "second": second
            })
            continue

        print("Unrecognized line:", line)

def get_coordinates(name, data, visited=None):
    if visited is None:
        visited = set()

    if name in visited:
        return None

    visited.add(name)

    instructions = [item for item in data if item["name"] == name]

    for item in instructions:

        # Absolute coordinates
        if item["type"] == "at":
            return (item["x"], item["y"])

        # Relative coordinates
        elif item["type"] == "from":
            reference = get_coordinates(item["reference"], data, visited.copy())

            if reference is not None:
                return (
                    reference[0] + item["dx"],
                    reference[1] + item["dy"]
                )

        # Between two points
        elif item["type"] == "between":
            first = get_coordinates(item["first"], data, visited.copy())
            second = get_coordinates(item["second"], data, visited.copy())

            if first is not None and second is not None:
                return (
                    (first[0] + second[0]) / 2,
                    (first[1] + second[1]) / 2
                )

    return None

print(get_coordinates("HPNC", data))

for item in data:
    if item["name"] == "HPNC":
        print(item)