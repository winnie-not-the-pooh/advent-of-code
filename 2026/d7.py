import re
import numpy as np

# -------------------------
# 1. READ INPUT
# -------------------------

data = []
target = "X"

with open("input.txt", "r") as file:
    for line in file:
        line = line.strip()

        # NAME is at X,Y
        match = re.fullmatch(r"(.+?) is at (-?\d+),\s*(-?\d+)", line)

        if match:
            name, x, y = match.groups()

            data.append({
                "type": "at",
                "name": name,
                "x": int(x),
                "y": int(y)
            })
            continue

        # NAME is +/-X,+/-Y from OTHER
        match = re.fullmatch(
            r"(.+?) is ([+-]\d+),\s*([+-]\d+) from (.+)", line
        )

        if match:
            name, dx, dy, ref = match.groups()

            data.append({
                "type": "from",
                "name": name,
                "dx": int(dx),
                "dy": int(dy),
                "reference": ref
            })
            continue

        # NAME is between FIRST and SECOND
        match = re.fullmatch(
            r"(.+?) is between (.+?) and (.+)", line
        )

        if match:
            name, first, second = match.groups()

            data.append({
                "type": "between",
                "name": name,
                "first": first,
                "second": second
            })
            continue

        print("Unrecognized:", line)


# -------------------------
# 2. GET ALL POINT NAMES
# -------------------------

all_names = set()

for item in data:

    all_names.add(item["name"])

    if item["type"] == "from":
        all_names.add(item["reference"])

    elif item["type"] == "between":
        all_names.add(item["first"])
        all_names.add(item["second"])


# -------------------------
# 3. FIND TARGET CONNECTED COMPONENT
# -------------------------

if target not in all_names:
    raise ValueError(f"Target {target} does not exist in input")

connected = {target}

changed = True

while changed:

    changed = False

    for item in data:

        if item["type"] == "at":
            points = {item["name"]}

        elif item["type"] == "from":
            points = {
                item["name"],
                item["reference"]
            }

        elif item["type"] == "between":
            points = {
                item["name"],
                item["first"],
                item["second"]
            }

        # If any point is connected, include all points
        if connected.intersection(points):

            before = len(connected)
            connected.update(points)

            if len(connected) > before:
                changed = True


print("\nTarget:", target)
print("Connected points:", len(connected))


# -------------------------
# 4. CREATE VARIABLES
# -------------------------

variables = sorted(connected)

index = {
    name: i
    for i, name in enumerate(variables)
}

n = len(variables)


# -------------------------
# 5. BUILD EQUATIONS
# -------------------------

A = []
B = []


def add_coefficient(coeffs, name, value):
    """Add coefficients together, including repeated names."""
    coeffs[name] = coeffs.get(name, 0) + value


for item in data:

    coeffs = {}

    if item["type"] == "at":

        # NAME = (x, y)
        add_coefficient(coeffs, item["name"], 1)

        rhs = (item["x"], item["y"])

    elif item["type"] == "from":

        # NAME - REFERENCE = (dx, dy)
        add_coefficient(coeffs, item["name"], 1)
        add_coefficient(coeffs, item["reference"], -1)

        rhs = (item["dx"], item["dy"])

    elif item["type"] == "between":

        # NAME is the midpoint of FIRST and SECOND
        # 2*NAME - FIRST - SECOND = 0

        add_coefficient(coeffs, item["name"], 2)
        add_coefficient(coeffs, item["first"], -1)
        add_coefficient(coeffs, item["second"], -1)

        rhs = (0, 0)

    # Only use instructions in target's connected component
    if not set(coeffs).issubset(connected):
        continue

    row = np.zeros(n)

    for name, coefficient in coeffs.items():
        row[index[name]] += coefficient

    A.append(row)
    B.append(rhs)


A = np.array(A, dtype=float).reshape(len(A), n)
B = np.array(B, dtype=float).reshape(len(B), 2)


# -------------------------
# 6. SOLVE USING LSTSQ
# -------------------------

print("\nSystem:")
print("Variables:", n)
print("Equations:", len(A))

if len(A) == 0:
    raise ValueError("No equations found for target.")

result, residuals, rank, singular_values = np.linalg.lstsq(
    A, B, rcond=None
)

print("Rank:", rank)
print("Degrees of freedom:", n - rank)


# -------------------------
# 7. CHECK CONSISTENCY
# -------------------------

calculated = A @ result
error = np.max(np.abs(calculated - B))

print("Maximum equation error:", error)

if error > 1e-7:
    raise ValueError(
        "The equations are inconsistent. "
        "Check the input relationships."
    )


# -------------------------
# 8. CHECK WHETHER TARGET IS UNIQUE
# -------------------------

# Find the nullspace of A.
# Nullspace directions represent changes to coordinates
# that do not affect any of the equations.

_, _, vh = np.linalg.svd(A, full_matrices=True)

nullspace = vh[rank:, :]

target_index = index[target]

if len(nullspace) == 0:
    target_is_unique = True
else:
    target_is_unique = (
        np.linalg.norm(nullspace[:, target_index]) < 1e-8
    )


# -------------------------
# 9. PRINT TARGET COORDINATE
# -------------------------

def clean_number(value):
    if abs(value - round(value)) < 1e-8:
        return int(round(value))
    return round(float(value), 8)


print("\n-------------------------")
print("FINAL RESULTS")
print("-------------------------")

if target_is_unique:

    x, y = result[target_index]

    coordinate = (
        clean_number(x),
        clean_number(y)
    )

    print("Target:", target)
    print("Coordinate:", coordinate)

else:

    print("Target:", target)
    print("Target coordinate is underdetermined.")

    print("\nLstsq's provisional coordinate:")
    print(tuple(
        clean_number(v) for v in result[target_index]
    ))


print("\nTotal points:", len(all_names))
print("Points in target component:", len(connected))
print("Rank:", rank)
print("Unknown degrees of freedom:", n - rank)
