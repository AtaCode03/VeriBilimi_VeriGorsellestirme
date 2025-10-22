import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#median,quartile, min-max*1.5*IQR,outlier

nparray1 = np.array([5,7,9,15,20,22,25,30,32,35,37,40,50,55,60,100])

plt.figure(figsize=(6,5))
sns.boxplot(y=nparray1)
plt.title('Box Plot') #100 aykırı değer çıkar
plt.grid(True)
plt.show()