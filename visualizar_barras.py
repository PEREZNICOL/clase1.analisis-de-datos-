import matplotlib.pyplot as plt
import  pandas as pd

df = pd.read_csv("clase1.2deseptiembre/usuarios_app_limpieza.csv")


df['pais'].value_counts().plot(kind='bar')

plt.title('usuarios por pais')
plt.xlabel('pais')
plt.ylabel('cantidad de usuarios')
plt.show()