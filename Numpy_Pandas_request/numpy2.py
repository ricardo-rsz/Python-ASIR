import numpy as np

#terperaturas de 3 días a las 8:00, 14:00 y 20:00 horas
temperaturas = np.array([[20.5, 25, 22], 
                        [21.2, 26, 23], 
                        [19, 24.1, 21]])

print(temperaturas.shape)
print(temperaturas[2,2])
print(temperaturas[:,1])
print(temperaturas[1,:])
print(temperaturas.mean(axis=1).round(1))
print(temperaturas.mean(axis=0).round(1))