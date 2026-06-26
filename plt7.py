import matplotlib.pyplot as plt
import numpy as np

score = np.random.normal(loc = 80, scale = 2, size = 100)

plt.hist(score)

plt.show()
