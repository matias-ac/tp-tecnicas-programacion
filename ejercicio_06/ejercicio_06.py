"""
Escribir un algoritmo que permita al usuario ingresar 2 números y luego le 
indique el resultado de la división de esos dos números.
"""

dividendo: int
divisor: int
print('Ingrese un dividendo y un divisor para calcular la división')
dividendo = int(input('Dividendo: '))
divisor = int(input('Divisor: '))
resultado_division = dividendo / divisor
print('Resultado:', resultado_division)
