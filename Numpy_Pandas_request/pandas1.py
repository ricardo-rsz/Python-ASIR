import pandas as pd

data = pd.read_csv("notas2ASIR.csv")

print(data.head(3)) # Muestra las 3 primeras filas
print(data.tail(3)) # Muestra las 3 últimas filas
print(data.shape) # Muestra el número de filas y columnas
data.info() # Muestra información sobre el DataFrame
print(data.describe()) # Muestra estadísticas descriptivas de las columnas numéricas