import numpy as np

rng = np.random.default_rng()
dado = rng.integers(0, 7, size=100)

print(dado)
print(np.bincount(dado)[1:])