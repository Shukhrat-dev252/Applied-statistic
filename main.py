import matplotlib.pyplot as plt
import numpy as np
#Bar charts

country=np.array(["Argentina","Kyrgyzstan","Tajikstan","Spain","Germany"])
values=np.array([100,80,70,55,45])
plt.bar(country,values,color="red")
plt.title("Bar chart of country")
plt.xlabel("Country")
plt.ylabel("Values")
plt.show()