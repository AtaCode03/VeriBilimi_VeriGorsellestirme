import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('D:\\Projeler\\Veri Bilimi\\athlete_events.csv')

sns.set_theme()
sns.scatterplot(data=df, x='Height', y='Weight', hue='Sex',style='Medal',size = 'Age') #hue vurgulanmak istenen için, style data pointleri türe göre değiştirir.
plt.xlabel('Height')
plt.ylabel('Weight')
plt.title('Athletes')
plt.show()

# print(df['Medal'].unique())
#size ize data pointlerin boyutu değişir.

# ---- lineplot

sns.lineplot(data=df,x='Height',y='Weight')
plt.show()

#---- displot - Tek değişken
sns.set_style('white')
sns.displot(data=df,x='Height',hue='Sex')
plt.show()

#---- kdeplot
sns.kdeplot(data=df,x='Height') # hue ile daha anlamlı olur hue='Sex' gibi
plt.show()
#Verinin sürekli olasılık yoğunluğunu (KDE) gösterir

#barplot mum grafiği
#catplot mum ama nokta nokta şeklinde

sns.heatmap(df.corr(numeric_only=True)) # korealsyon ölmüş oluruz koyu ise yok açık ise var.
plt.show()