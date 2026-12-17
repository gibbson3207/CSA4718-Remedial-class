import numpy as np
import matplotlib.pyplot as plt

x = np.random.default_rng(42).normal(25, 4, 1000)

print("Estimated mean:", x.mean())
print("Estimated standard deviation:", x.std())

plt.hist(x, bins=30, density=True)
plt.title("Generated temperature distribution")
plt.xlabel("Temperature")
plt.ylabel("Density")
plt.show()
