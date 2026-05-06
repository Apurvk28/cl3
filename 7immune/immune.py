# Artificial Immune System for Structure Damage Classification

import random

# -----------------------------------
# DATASET
# -----------------------------------
# Features:
# [Crack Length, Vibration]

data = [
    [2, 1],   # No Damage
    [3, 2],   # No Damage
    [7, 8],   # Damage
    [8, 9],   # Damage
    [1, 2],   # No Damage
    [9, 7]    # Damage
]

# Labels
labels = [
    "No Damage",
    "No Damage",
    "Damage",
    "Damage",
    "No Damage",
    "Damage"
]

# -----------------------------------
# INITIAL ANTIBODIES
# -----------------------------------

antibodies = []

for i in range(3):

    antibody = [
        random.randint(1, 10),
        random.randint(1, 10)
    ]

    antibodies.append(antibody)

print("Initial Antibodies:")
print(antibodies)

# -----------------------------------
# DISTANCE FUNCTION
# -----------------------------------

def distance(x, y):

    return ((x[0] - y[0])**2 + (x[1] - y[1])**2) ** 0.5

# -----------------------------------
# TRAINING PHASE
# -----------------------------------

generations = 5

for generation in range(generations):

    print(f"\n===== Generation {generation+1} =====")

    for sample in data:

        # Find best matching antibody
        best_antibody = min(
            antibodies,
            key=lambda ab: distance(sample, ab)
        )

        print("Sample:", sample)
        print("Best Antibody:", best_antibody)

        # -----------------------------------
        # CLONING
        # -----------------------------------

        clone = best_antibody.copy()

        # -----------------------------------
        # MUTATION
        # -----------------------------------

        clone[0] += random.randint(-1, 1)
        clone[1] += random.randint(-1, 1)

        # Keep values in range
        clone[0] = max(0, clone[0])
        clone[1] = max(0, clone[1])

        # Replace weak antibody
        worst_antibody = max(
            antibodies,
            key=lambda ab: distance(sample, ab)
        )

        antibodies.remove(worst_antibody)

        antibodies.append(clone)

    print("Updated Antibodies:")
    print(antibodies)

# -----------------------------------
# TESTING PHASE
# -----------------------------------

print("\n===== TESTING =====")

test_sample = [8, 8]

best_match = min(
    antibodies,
    key=lambda ab: distance(test_sample, ab)
)

# Simple Classification Rule
if best_match[0] > 5:
    prediction = "Damage"
else:
    prediction = "No Damage"

print("Test Sample:", test_sample)
print("Matched Antibody:", best_match)
print("Predicted Class:", prediction)