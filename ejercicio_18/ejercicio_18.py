"""
Se necesita un algoritmo que permita al usuario ingrese un número 
e informe si el mismo es PAR o IMPAR (ver operador mod).
"""

numero: int
print('Ingrese un número')
numero = int(input('Numero: '))
if numero % 2 == 0:
    print('Es par')
else:
    print('Es impar')
    