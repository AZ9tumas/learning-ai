import numpy as np
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
y2 = [3, 6, 9, 12, 15]

plt.hist(y, color='green', alpha = 1, label='y', density=True)
plt.hist(y2, color='blue', alpha = 1, label='y2', density=True)
plt.xlabel("x")
plt.ylabel("Y")
plt.legend()
plt.show()