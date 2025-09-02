import matplotlib.pyplot as plt
import pandas as pd 
import seaborn as sns 

df = pd.read_csv("clase1.2deseptiembre/usuarios_app_limpieza.csv")

conteos = df['pais'].value_counts()
colors = sns.color_palette("pastel", len(conteos))

df = df.drop_duplicates(subset=['nombre','edad','pais','estado'])
df = df.dropna(subset=['edad'])

print(df)

plt.figure(figsize=(8,6))
sns.boxplot(x="pais", y="edad", data=df, palette="pastel")

plt.title("Distribución de edades por pais")
plt.xlabel("Pais")
plt.ylabel("Edad")
plt.show()
