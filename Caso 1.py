
#importar libreria numbpy

import numpy as np

#Definicion vectores de clientes como arreglos NumPy
cliente_A = np.array([5, 4, 3, 5])
cliente_B = np.array([4, 4, 2, 5])
cliente_C = np.array([1, 2, 5, 1])

#Calculo de  productos punto
producto_A_B = np.dot(cliente_A, cliente_B)
producto_A_C = np.dot(cliente_A, cliente_C)

print(f"Producto punto entre Cliente A y Cliente B: {producto_A_B}")
print(f"Producto punto entre Cliente A y Cliente C: {producto_A_C}")

#Logica para determinar similitud
if producto_A_B > producto_A_C:
    print("El Cliente A es más similar al Cliente B.")
elif producto_A_C > producto_A_B:
    print("El Cliente A es más similar al Cliente C.")
else:
    print("El Cliente A tiene la misma similitud con B y C.")