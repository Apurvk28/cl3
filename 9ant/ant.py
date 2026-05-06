# Ant Colony Optimization for Traveling Salesman Problem

import random
import numpy as np

# -----------------------------------
# DISTANCE MATRIX
# -----------------------------------
# Cities: A, B, C, D

distances = np.array([
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
])

num_cities = len(distances)

# -----------------------------------
# ACO PARAMETERS
# -----------------------------------

num_ants = 5
num_iterations = 10

alpha = 1      # Pheromone importance
beta = 2       # Distance importance
evaporation = 0.5

# -----------------------------------
# INITIAL PHEROMONE MATRIX
# -----------------------------------

pheromone = np.ones((num_cities, num_cities))

# -----------------------------------
# CALCULATE ROUTE DISTANCE
# -----------------------------------

def route_distance(route):

    total = 0

    for i in range(len(route) - 1):

        total += distances[route[i]][route[i+1]]

    # Return to starting city
    total += distances[route[-1]][route[0]]

    return total

# -----------------------------------
# GENERATE ROUTE
# -----------------------------------

def generate_route():

    route = []

    visited = set()

    current_city = random.randint(0, num_cities - 1)

    route.append(current_city)

    visited.add(current_city)

    while len(route) < num_cities:

        probabilities = []

        for city in range(num_cities):

            if city not in visited:

                pheromone_value = pheromone[current_city][city] ** alpha

                heuristic_value = (
                    1 / distances[current_city][city]
                ) ** beta

                probabilities.append(
                    (city, pheromone_value * heuristic_value)
                )

        # Normalize probabilities
        total = sum(p[1] for p in probabilities)

        probabilities = [
            (city, prob / total)
            for city, prob in probabilities
        ]

        # Roulette wheel selection
        r = random.random()

        cumulative = 0

        for city, prob in probabilities:

            cumulative += prob

            if r <= cumulative:

                next_city = city

                break

        route.append(next_city)

        visited.add(next_city)

        current_city = next_city

    return route

# -----------------------------------
# MAIN ACO LOOP
# -----------------------------------

best_route = None
best_distance = float('inf')

for iteration in range(num_iterations):

    print(f"\n===== Iteration {iteration+1} =====")

    all_routes = []

    for ant in range(num_ants):

        route = generate_route()

        distance = route_distance(route)

        all_routes.append((route, distance))

        print("Ant Route:", route)
        print("Distance:", distance)

        # Update best route
        if distance < best_distance:

            best_distance = distance

            best_route = route

    # -----------------------------------
    # PHEROMONE EVAPORATION
    # -----------------------------------

    pheromone *= (1 - evaporation)

    # -----------------------------------
    # PHEROMONE UPDATE
    # -----------------------------------

    for route, distance in all_routes:

        for i in range(len(route) - 1):

            a = route[i]
            b = route[i+1]

            pheromone[a][b] += 1 / distance

# -----------------------------------
# FINAL RESULT
# -----------------------------------

print("\n===== BEST ROUTE FOUND =====")

city_names = ['A', 'B', 'C', 'D']

best_path = [city_names[i] for i in best_route]

print("Best Route:", best_path)

print("Shortest Distance:", best_distance)