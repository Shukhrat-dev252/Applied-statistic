import matplotlib.pyplot as plt
import numpy as np
scores=np.random.normal(loc=10,scale=5,size=100)
plt.hist(scores,bins=10)
plt.show()