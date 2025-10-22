import numpy as np
import matplotlib.pyplot as plt

print(plt.style.available)

with plt.style.context('dark_background'): #geçici atama
    plt.plot([1,2,3],[3,2,1])
    plt.show()

#plt.style.use('ggplot') tüm grafikler değiştirilmediği sürece ggplot olarak ayarlanır.
