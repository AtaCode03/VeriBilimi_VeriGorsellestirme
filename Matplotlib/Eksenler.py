#yanyana 2 grafik çizmek için

import numpy as np
import matplotlib.pyplot as plt

np_array1 = np.linspace(0,10,10) # aynı aralıkta 0-10 a kadar 10 tane veri ver
np_array2 = np_array1 ** 3

plt.subplot(1,2,1) # 2tane çiz ama 1. için
plt.plot(np_array1,np_array2,'r')
plt.subplot(1,2,2)
plt.plot(np_array2,np_array1,'g')
plt.show()

###
# plt.figure() altına plt.show() yaparsak her çizim ayrı pencerede gözükür.