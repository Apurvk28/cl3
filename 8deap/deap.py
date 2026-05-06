# DEAP (Distributed Evolutionary Algorithm) using Python

import random
from deap import base, creator, tools, algorithms

# -----------------------------------
# FITNESS FUNCTION
# -----------------------------------
# Objective:
# Maximize f(x) = x^2

def fitness_function(individual):

    x = individual[0]

    return (x * x,)

# -----------------------------------
# CREATE FITNESS AND INDIVIDUAL
# -----------------------------------

creator.create(
    "FitnessMax",
    base.Fitness,
    weights=(1.0,)
)

creator.create(
    "Individual",
    list,
    fitness=creator.FitnessMax
)

# -----------------------------------
# TOOLBOX
# -----------------------------------

toolbox = base.Toolbox()

# Attribute generator
toolbox.register(
    "attr_int",
    random.randint,
    1,
    10
)

# Structure initializers
toolbox.register(
    "individual",
    tools.initRepeat,
    creator.Individual,
    toolbox.attr_int,
    n=1
)

toolbox.register(
    "population",
    tools.initRepeat,
    list,
    toolbox.individual
)

# Register fitness function
toolbox.register(
    "evaluate",
    fitness_function
)

# Genetic operators
toolbox.register(
    "mate",
    tools.cxTwoPoint
)

toolbox.register(
    "mutate",
    tools.mutFlipBit,
    indpb=0.1
)

toolbox.register(
    "select",
    tools.selTournament,
    tournsize=3
)

# -----------------------------------
# CREATE POPULATION
# -----------------------------------

population = toolbox.population(n=10)

# -----------------------------------
# EVOLUTIONARY ALGORITHM
# -----------------------------------

generations = 5

for generation in range(generations):

    print(f"\n===== Generation {generation+1} =====")

    # Evaluate fitness
    fitnesses = list(map(toolbox.evaluate, population))

    for individual, fitness in zip(population, fitnesses):

        individual.fitness.values = fitness

    # Print population
    for individual in population:

        print(
            "Individual:",
            individual,
            "Fitness:",
            individual.fitness.values
        )

    # -----------------------------------
    # SELECTION
    # -----------------------------------

    offspring = toolbox.select(
        population,
        len(population)
    )

    offspring = list(map(toolbox.clone, offspring))

    # -----------------------------------
    # CROSSOVER
    # -----------------------------------

    for child1, child2 in zip(
        offspring[::2],
        offspring[1::2]
    ):

        if random.random() < 0.7:

            toolbox.mate(child1, child2)

            del child1.fitness.values
            del child2.fitness.values

    # -----------------------------------
    # MUTATION
    # -----------------------------------

    for mutant in offspring:

        if random.random() < 0.2:

            toolbox.mutate(mutant)

            del mutant.fitness.values

    # -----------------------------------
    # RE-EVALUATE FITNESS
    # -----------------------------------

    invalid_individuals = [
        ind for ind in offspring
        if not ind.fitness.valid
    ]

    fitnesses = map(
        toolbox.evaluate,
        invalid_individuals
    )

    for ind, fit in zip(
        invalid_individuals,
        fitnesses
    ):

        ind.fitness.values = fit

    # Replace old population
    population[:] = offspring

# -----------------------------------
# BEST SOLUTION
# -----------------------------------

best_individual = tools.selBest(
    population,
    1
)[0]

print("\n===== BEST SOLUTION =====")

print("Best Individual:", best_individual)

print(
    "Best Fitness:",
    best_individual.fitness.values
)