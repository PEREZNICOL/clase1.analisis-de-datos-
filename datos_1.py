import pandas as pd

#cargar los datos 
df = pd.read_csv("clase1.2deseptiembre/usuarios_app.csv")

#ver las primeras filas 
print(df.head())

#informacion general base de datos 
print(df.info())

#estadisticas basicas
print(df.describe())


