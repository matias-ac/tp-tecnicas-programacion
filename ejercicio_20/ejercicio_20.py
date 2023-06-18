mayor = float
print('Ingrese tres numeros')
numero_1 = float(input("Numero 1: "))
numero_2 = float(input("Numero 2: "))
numero_3 = float(input("Numero 3: "))

mayor = numero_1
if numero_2 > mayor:
    mayor = numero_2

if numero_3 > mayor:
    mayor = numero_3

print('El mayor numero es: ', mayor)



 