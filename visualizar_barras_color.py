
import matplotlib.pyplot as plt
import pandas as pd 
import seaborn as sns 

df = pd.read_csv("clase1.2deseptiembre/usuarios_app_limpieza.csv")

conteos = df['pais'].value_counts()
colors = sns.color_palette("pastel", len(conteos))
ax = conteos.plot(kind="bar", color=colors)

plt.title("Usuarios por país")
plt.xlabel("Pais")
plt.ylabel("Cantidad de usuarios")
plt.show()