import numpy as np

P = np.array([
    [0.5, 0.5, 0.0],
    [0.5, 0.0, 1.0],
    [0.0, 0.5, 0.0]
])

values, vectors = np.linalg.eig(P)

i = np.argmin(abs(values - 1))

rank = abs(vectors[:, i].real)
rank = rank / rank.sum()

print("Eigenvalues:", values)
print("Page importance scores:", rank)
