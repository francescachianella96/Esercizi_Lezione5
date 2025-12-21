import numpy as np

a = np.array ([1,2,3])
print (a*2)

import pandas as pd

df = pd.read_csv("dati.csv")
print (df.head())

import matplotlib.pyplot as plt

plt.plot( [1, 2,3], [2, 4, 6])
plt.show()

from sklearn.linear_model import LinearRegression