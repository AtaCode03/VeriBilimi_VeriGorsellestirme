import numpy as np
import matplotlib.pyplot as plt


age_list = [10,20,30,30,30,40,50,60,70,80]
weight_list = [30,60,85,85,86,80,70,65,65,60]

plt.plot(age_list,weight_list,'y') # 'y' = yellow, 'g' = green
# plt.savefig('1.png') # kaydetmeye yarar
plt.xlabel('Age')
plt.ylabel('Weight')
plt.title('Age-Weight Table')
plt.show()