import numpy as np

# 1. Una tienda hace un 10 % de descuento.
precios = np.array([10, 25, 4, 60, 15])
print("Ejercicio 1")
# a) Calcula los precios rebajados (multiplica por 0,9).
precios_rebajados = precios * 0.9
print("Precios rebajados:", precios_rebajados)
print()

# b) ¿Cuántos productos costaban más de 20 € antes de la rebaja?
productos_mas_20 = np.sum(precios > 20)
print("Productos que costaban más de 20 €:", productos_mas_20)
print()



# 2. Calcula la edad media (con 1 decimal), la mayor, la menor y cuántos alumnos tienen 20 años o más.
print("Ejercicio 2")
edades = np.array([19, 20, 22, 19, 21, 25, 20])
print("Edad media:", edades.mean().round(1))
print("Edad mayor:", edades.max())
print("Edad menor:", edades.min())
print("Alumnos con 20 años o más:", edades[edades >= 20].size)
print()




# 3. Los pasos que ha dado una persona cada día:
print("Ejercicio 3")

pasos = np.array([5000, 8200, 3100, 10500, 7000, 12000, 4500])
# a) ¿Cuántos pasos ha dado en total?
print("Pasos totales:", pasos.sum())
print()

# b) Muestra solo los días en que superó los 7000 pasos. ¿Cuántos días fueron?
dias_superiores = pasos[pasos > 7000]
print("Días con más de 7000 pasos:", dias_superiores)
print("Número de días con más de 7000 pasos:", dias_superiores.size)
print()




# 4. Simula 100 lanzamientos de una moneda con rng.integers(0, 2, size=100), donde 0 es cara y 1 es cruz. Usa la semilla 42. ¿Cuántas caras y cuántas cruces han salido?
print("Ejercicio 4")

rng = np.random.default_rng(42)
lanzamientos = rng.integers(0, 2, size=100)
caras = sum(lanzamientos == 0)
cruces = sum(lanzamientos == 1)
print("Número de caras:", caras)
print("Número de cruces:", cruces)
print()




# 5. Convierte estas distancias de carreras a millas (1 km = 0,621 millas), redondeando a 1 decimal:
print("Ejercicio 5")

km = np.array([5, 10, 21, 42])
millas = km * 0.621
print("Distancias en millas:", millas.round(1))