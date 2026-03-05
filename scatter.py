import matplotlib.pyplot as plt
import numpy as np
from matplotlib.pyplot import legend

hour=np.array([1,2,3,4,5,6,7,8,9])
grade=np.array([100,80,50,90,100,90,70,60,80])
plt.scatter(hour,grade,color="red",
            alpha=1)
hour=np.array([1,2,3,4,5,6,7,8,9])
plt.title("Test score")
plt.xlabel("Hours")
plt.ylabel("Score")
#(plt,legend())with can  show the which dot belong
plt.show()