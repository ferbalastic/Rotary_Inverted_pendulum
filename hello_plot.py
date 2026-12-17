import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('default')

x = np.linspace(0,10,200)
y = np.sin(x)

plt.figure(figsize=(8,5))
plt.plot(x,y)
plt.xlabel('X values')
plt.ylabel('sin(X)')
plt.title('Sine Wave')
plt.grid(True)
plt.show()
