import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#https://github.com/mwaskom/seaborn-data


df_titanic = sns.load_dataset('titanic')

sns.set_theme()
sns.boxplot(data=df_titanic,x='class',y='age')
plt.show()

sns.set_theme(style="whitegrid")

sns.countplot(
    data=df_titanic,
    x="class",
    hue="survived",  # hayatta kalma durumu
)
plt.title("Sınıfa Göre Hayatta Kalma (Survived) Sayısı")
plt.show()