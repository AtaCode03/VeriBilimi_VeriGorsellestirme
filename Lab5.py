import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('ticari.txt',sep='\t',encoding='utf-16')


#Veri Manipülasyonu
data['Kategori'] = data['Unnamed: 5']


data = data.drop(['Unnamed: 5'],axis=1)
data = data.drop(['Unnamed: 7'],axis=1)
data = data.drop(['Unnamed: 8'],axis=1)


data['ihracat'] = data['ihracat'].fillna(data['ihracat'].mean())
data['ithalat'] = data['ithalat'].fillna(data['ithalat'].mean())
data['GSYH'] = data['GSYH'].fillna(data['GSYH'].mean())
data['Tarih'] = data['Tarih'].str.replace("'", "")
data['Tarih'] = pd.to_datetime(data['Tarih'], format='%Y/%m/%d', errors='coerce')
data['Tarih'] = data['Tarih'].fillna('Bilinmiyor')


#Veri Görselleştirme

#•	İhracat verisini özetleyen kutu grafiğini çiziniz ve bu grafiği yorumlayınız.

plt.figure(figsize=(6,5))
sns.boxplot(data=data,y='ihracat')
plt.title('İhracat Verileri')
plt.grid(True)
plt.show()

#•	Aylara göre GSYH’deki değişimi gösteren çizgi grafiğini çiziniz.

data['ihracat_degisimi'] = data['ihracat'].diff()
print(data)
plt.plot(data['Aylar'],data['ihracat_degisimi'])
plt.show()

#•	Kategorilerin dağılımını temsil eden pasta grafiğini çiziniz.

kategori_sayilari = data['Kategori'].value_counts()
plt.figure(figsize=(8,8))
plt.pie(kategori_sayilari.values,labels=kategori_sayilari.index,autopct='%1.1f%%')
plt.title('Kategorilerin Dağılımı')
plt.show()