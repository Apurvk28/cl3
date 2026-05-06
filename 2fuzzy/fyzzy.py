# Fuzzy Set Operations and Fuzzy Relations

# Define fuzzy sets
A = {'x1': 0.2, 'x2': 0.5, 'x3': 0.7}
B = {'x1': 0.6, 'x2': 0.4, 'x3': 0.8}

print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)

# -----------------------------------
# UNION
# -----------------------------------
union = {}

for key in A:
    union[key] = max(A[key], B[key])

print("\nUnion of A and B:")
print(union)

# -----------------------------------
# INTERSECTION
# -----------------------------------
intersection = {}

for key in A:
    intersection[key] = min(A[key], B[key])

print("\nIntersection of A and B:")
print(intersection)

# -----------------------------------
# COMPLEMENT
# -----------------------------------
complement_A = {}

for key in A:
    complement_A[key] = 1 - A[key]

print("\nComplement of A:")
print(complement_A)

# -----------------------------------
# DIFFERENCE (A - B)
# -----------------------------------
difference = {}

for key in A:
    difference[key] = min(A[key], 1 - B[key])

print("\nDifference of A - B:")
print(difference)

# -----------------------------------
# CARTESIAN PRODUCT (FUZZY RELATION)
# -----------------------------------
relation_R = []

print("\nCartesian Product (Fuzzy Relation R):")

for a in A:
    row = []
    for b in B:
        value = min(A[a], B[b])
        row.append(value)
        print(f"({a},{b}) = {value}")
    relation_R.append(row)

# -----------------------------------
# SECOND FUZZY RELATION S
# -----------------------------------
C = {'y1': 0.3, 'y2': 0.9, 'y3': 0.5}

relation_S = []

for b in B:
    row = []
    for c in C:
        value = min(B[b], C[c])
        row.append(value)
    relation_S.append(row)

# -----------------------------------
# MAX-MIN COMPOSITION
# -----------------------------------
composition = [[0 for j in range(len(C))] for i in range(len(A))]

for i in range(len(A)):
    for j in range(len(C)):
        values = []

        for k in range(len(B)):
            values.append(min(relation_R[i][k], relation_S[k][j]))

        composition[i][j] = max(values)

# -----------------------------------
# DISPLAY MAX-MIN COMPOSITION
# -----------------------------------
print("\nMax-Min Composition:")

for row in composition:
    print(row)