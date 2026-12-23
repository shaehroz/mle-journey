import numpy as np

rng = np.random.defalt.rng(0)

for n in [10, 100]:
    samples = rng.exponential(scale = 2.0, size = (100000, n)) #vectorisation
    m = samples.mean(axis = 1)
    s = samples.std(axis = 1, ddof = 1)

    lower = 
    upper = 

    covered = (lower <= 2.0) & (2.0 <= upper)
    