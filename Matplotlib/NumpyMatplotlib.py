import numpy as np
import matplotlib.pyplot as plt

age_list = [10,20,30,30,30,40,50,60,70,80]
weight_list = [30,60,85,85,86,80,70,65,65,60]

age_list = np.array(age_list)
weight_list = np.array(weight_list)
# plt.plot(age_list,weight_list,'g') # 'y' = yellow, 'g' = green
# plt.xlabel('Age')
# plt.ylabel('Weight')
# plt.title('Age-Weight Table')
# plt.show()

np_array1 = np.linspace(0,10,10) # aynı aralıkta 0-10 a kadar 10 tane veri ver
np_array2 = np_array1 ** 3
plt.plot(np_array1,np_array2,'b*') # *= data point, - = düz çizgi, *- = hem data point hem yıldız 
plt.show()

