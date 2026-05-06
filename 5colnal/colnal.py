# Clonal Selection Algorithm using Python

import random

# -----------------------------------
# FITNESS FUNCTION
# -----------------------------------
# Objective:
# Maximize f(x) = x^2

def fitness(x):
    return x * x

# -----------------------------------
# INITIAL POPULATION
# -----------------------------------

population_size = 5

population = []

for i in range(population_size):
    population.append(random.randint(1, 10))

print("Initial Population:")
print(population)

# -----------------------------------
# CLONAL SELECTION ALGORITHM
# -----------------------------------

generations = 5

for generation in range(generations):

    print(f"\n===== Generation {generation+1} =====")

    # -----------------------------------
    # FITNESS EVALUATION
    # -----------------------------------

    fitness_values = []

    for individual in population:
        fit = fitness(individual)
        fitness_values.append(fit)

    print("Fitness Values:")
    print(fitness_values)

    # -----------------------------------
    # SELECT BEST INDIVIDUAL
    # -----------------------------------

    best_index = fitness_values.index(max(fitness_values))

    best_individual = population[best_index]

    print("Best Individual:", best_individual)

    # -----------------------------------
    # CLONING
    # -----------------------------------

    clones = []

    for i in range(3):
        clones.append(best_individual)

    print("Clones:")
    print(clones)

    # -----------------------------------
    # MUTATION
    # -----------------------------------

    mutated_clones = []

    for clone in clones:

        mutation = random.randint(-2, 2)

        new_clone = clone + mutation

        # Prevent negative values
        if new_clone < 0:
            new_clone = 0

        mutated_clones.append(new_clone)

    print("Mutated Clones:")
    print(mutated_clones)

    # -----------------------------------
    # CREATE NEW POPULATION
    # -----------------------------------

    population.extend(mutated_clones)

    # Sort based on fitness
    population = sorted(
        population,
        key=fitness,
        reverse=True
    )

    # Keep best individuals only
    population = population[:population_size]

    print("New Population:")
    print(population)

# -----------------------------------
# FINAL BEST SOLUTION
# -----------------------------------

best_solution = max(population, key=fitness)

print("\n===== FINAL BEST SOLUTION =====")
print("Best Value:", best_solution)
print("Fitness:", fitness(best_solution))