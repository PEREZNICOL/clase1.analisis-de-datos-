import pandas as pd

#cargar datos 
df = pd.read_csv("clase1.2deseptiembre/usuarios_app_limpieza.csv")

#ver las primeras filas 
print(df.head())

#informacion general base de datos 
print(df.info())

#estadisticas basicas
print(df.describe())

#limpieza de datos 
df = df.drop_duplicates(subset=['nombre','edad','pais','estado'])

#rellenar valores nulos en "edad" con el promedio 
df['edad'] = df['edad'].fillna(df['edad'].mean())

#filtrar usuarios activos 
usuarios_activos = df[df['estado'] == 'activo']

print(usuarios_activos)