# Se requiere de un algoritmo que calcule la tabla de multiplicar del número que el usuario desee. DF - PS - PY

numero = int(input('Ingrese que tabla de multiplicar precisa: '))

print("Tabla de multiplicar del",numero)
for i in range(1,11):
    resultado = numero * i
    print(numero,"x",i,"=",resultado)