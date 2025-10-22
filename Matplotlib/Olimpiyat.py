import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('D:\\Projeler\\Veri Bilimi\\athlete_events.csv')

age_medal_count = df[df['Medal'].notnull()].groupby('Age').size()
print(age_medal_count)

plt.plot(age_medal_count.index, age_medal_count.values) #Yaşlar , madalya sayısı
plt.xlabel('Yaş')
plt.ylabel('Madalya Sayısı')
plt.title('Yaşa Göre Madalya Sayısı')
plt.show()



