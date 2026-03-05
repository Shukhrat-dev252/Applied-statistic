import matplotlib.pyplot as plt
import numpy as np
x=np.array([2023,2024,2025,2026,2027])
y=np.array([30,40,90,100,36])
plt.grid(axis='x')
plt.title("Simple Linear Regression",fontsize=20,
          color="green")
plt.xlabel("Years",fontsize=20,
          color="red")
plt.ylabel("Salary",fontsize=20,
           color="#2dbefd")
plt.plot(x,y,marker='.',
         markersize=10)

plt.show()

#Bar charts

country=np.array['Argentina','Kyrgyzstan','Tajikstan','Spain','Germany']
values=np.array[100,80,70,55,45]
plt.bar(country,values)
plt.show()