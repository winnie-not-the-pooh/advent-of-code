import numpy as np
import pandas as pd
from collections import deque

graph = {}

with open("input.txt", "r") as file:
    for line in file:
        ID, linked = line.strip().split("-")

        ID = int(ID)
        linked = [int(x) for x in linked.split(",")]

        graph[ID] = linked

#make links bidirectional
for ID, linked in list(graph.items()):
    for neighbour in linked:
        graph.setdefault(neighbour, [])

        if ID not in graph[neighbour]:
            graph[neighbour].append(ID)

# graph centre is the shortest distance from every node to every other node
# part 1
def bfs_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbour in graph[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)

    return distances 

def bfs(graph, start):
    distances = bfs_distances(graph, start)
    return max(distances.values())

eccentricity = {}

for ID in graph:
    eccentricity[ID] = bfs(graph, ID)

middle = min(eccentricity, key=eccentricity.get)

print("Middle ID:", middle)
print("Maximum distance:", eccentricity[middle])


# part 2 
known_coordinates = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35) 
}

target_id = 2026 # 7 # should be 12,22 

target_distances = {}

for ID in known_coordinates:
    distances = bfs_distances(graph, ID)
    target_distances[ID] = distances[target_id]

print(target_distances)

def trilateration(target_id, graph, known_coordinates):

    # Get distances from each known ID to target
    target_distances = {}

    for ID in known_coordinates:
        distances = bfs_distances(graph, ID)
        target_distances[ID] = distances[target_id]

    candidates = []

    # Search possible coordinates
    for x in range(-100, 101):
        for y in range(-100, 101):

            valid = True

            for ID, (known_x, known_y) in known_coordinates.items():

                calculated_distance = (
                    abs(x - known_x) + abs(y - known_y)
                )

                if calculated_distance != target_distances[ID]:
                    valid = False
                    break

            if valid:
                candidates.append((x, y))

    return candidates


candidates = trilateration(target_id, graph, known_coordinates)

print("Possible coordinates:", candidates)
# answer was 32,50