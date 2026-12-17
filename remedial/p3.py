import numpy as np

A = np.array([[2, 1], [5, 3]], dtype=float)

det = np.linalg.det(A)

print("Determinant:", det)
print("Rank:", np.linalg.matrix_rank(A))

if not np.isclose(det, 0):
    print("Inverse:\n", np.linalg.inv(A))
    print("Invertible: Yes")
else:
    print("Inverse does not exist")
