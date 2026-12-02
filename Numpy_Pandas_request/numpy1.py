import numpy as np

notas = np.array([2.0, 3.25, 5.0, 6.0, 7.0, 8.0, 9.0])
print(notas)
print(type(notas))

print()
print("tipo de datos")

print(np.arange(0, 100, 5))
print(np.linspace(0, 100, 10))
print(np.random.rand(5))
print(np.random.randint(0, 100, 10))
print(np.zeros((3, 4)))

print()
print("Operaciones con arrays")
print(notas.mean())
print(notas.max())
print(notas.min())

print("****** Filtrado de arrays")
print(notas >= 7.0)
print(notas[notas >= 7.0])

print((notas >= 7.0).sum())

print(np.where(notas >= 5.0, "Aprobado", "Suspenso"))