import numpy as np
from scipy.stats import skew

rng = np.random.default_rng(0)

for n in [2, 10, 100]:
    samples = rng.exponential(scale = 2.0, size = (100000, n))
    means = samples.mean(axis = 1)

    print("n = " + str(n))
    print("SD of means: " + str(np.std(means)))
    print("Predicted:   " + str(2.0 / np.sqrt(n)))
    print("Skewness:    " + str(skew(means)))





a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a.shape) # 2 rows 3 columns so result is (2,3)
print(a.mean(axis = 0)) #takes avg of columns returns one vector so in this example we get (2.5, 3.5, 4.5)
print(a.mean(axis = 1)) #takes avg of rows and returns one vector so in this example we get (2, 5)


print(a - a.mean(axis = 1, keepdims = True))
