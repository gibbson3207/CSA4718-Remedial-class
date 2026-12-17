import numpy as np

a = np.array([2, 5, 7])
b = np.array([4, 1, 6])

print("Euclidean:", np.linalg.norm(a - b))
print("Manhattan:", np.sum(np.abs(a - b)))
