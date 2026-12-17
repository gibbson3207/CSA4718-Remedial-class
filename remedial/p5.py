import numpy as np

a = np.array([4, 2, 5])
b = np.array([3, 2, 4])

dot = np.dot(a, b)

cosine = dot / (np.linalg.norm(a) * np.linalg.norm(b))

print("Dot product:", dot)
print("Cosine similarity:", cosine)
