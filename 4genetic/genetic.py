# Hybrid Genetic Algorithm - Neural Network
# Application: Spray Drying of Coconut Milk

import numpy as np
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error
import random

# -----------------------------------
# SAMPLE DATASET
# -----------------------------------
# Inputs:
# [Temperature, Flow Rate, Pressure]

X = np.array([
    [150, 20, 4],
    [160, 22, 5],
    [170, 18, 6],
    [180, 25, 5],
    [190, 20, 7]
])

# Output:
# Moisture Content

y = np.array([5.2, 4.8, 3.5, 4.0, 2.8])

# -----------------------------------
# GENETIC ALGORITHM PARAMETERS
# -----------------------------------

population_size = 10
generations = 20
mutation_rate = 0.1

# -----------------------------------
# CREATE INITIAL POPULATION
# -----------------------------------

population = []

for _ in range(population_size):

    # Random hidden neurons between 2 and 10
    hidden_neurons = random.randint(2, 10)

    # Random learning rate
    learning_rate = random.uniform(0.001, 0.1)

    population.append([hidden_neurons, learning_rate])

# -----------------------------------
# FITNESS FUNCTION
# -----------------------------------

def fitness(solution):

    hidden_neurons = solution[0]
    learning_rate = solution[1]

    # Neural Network Model
    model = MLPRegressor(
        hidden_layer_sizes=(hidden_neurons,),
        learning_rate_init=learning_rate,
        max_iter=500,
        random_state=1
    )

    # Train model
    model.fit(X, y)

    # Predict output
    predictions = model.predict(X)

    # Calculate error
    mse = mean_squared_error(y, predictions)

    # Lower MSE = Better fitness
    return 1 / (mse + 1)

# -----------------------------------
# GENETIC ALGORITHM
# -----------------------------------

for generation in range(generations):

    # Evaluate fitness
    fitness_values = []

    for individual in population:
        fitness_values.append(fitness(individual))

    # Sort population based on fitness
    sorted_population = [
        x for _, x in sorted(
            zip(fitness_values, population),
            reverse=True
        )
    ]

    # Select best two parents
    parent1 = sorted_population[0]
    parent2 = sorted_population[1]

    # -----------------------------------
    # CROSSOVER
    # -----------------------------------

    child1 = [
        parent1[0],
        parent2[1]
    ]

    child2 = [
        parent2[0],
        parent1[1]
    ]

    # -----------------------------------
    # MUTATION
    # -----------------------------------

    if random.random() < mutation_rate:
        child1[0] = random.randint(2, 10)

    if random.random() < mutation_rate:
        child2[1] = random.uniform(0.001, 0.1)

    # Replace worst solutions
    sorted_population[-1] = child1
    sorted_population[-2] = child2

    population = sorted_population

    print(f"\nGeneration {generation+1}")
    print("Best Solution:", parent1)

# -----------------------------------
# FINAL BEST SOLUTION
# -----------------------------------

best_solution = population[0]

print("\n===== OPTIMIZED PARAMETERS =====")
print("Hidden Neurons:", best_solution[0])
print("Learning Rate:", best_solution[1])

# -----------------------------------
# FINAL NEURAL NETWORK MODEL
# -----------------------------------

final_model = MLPRegressor(
    hidden_layer_sizes=(best_solution[0],),
    learning_rate_init=best_solution[1],
    max_iter=500,
    random_state=1
)

final_model.fit(X, y)

# Test prediction
test_input = np.array([[175, 19, 5]])

prediction = final_model.predict(test_input)

print("\nPredicted Moisture Content:")
print(prediction[0])