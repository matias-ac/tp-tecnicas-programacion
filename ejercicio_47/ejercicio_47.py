# Se tienen 3 arreglos (desordenados) notas1, notas2 y prom, cada arreglo tiene un tamaño de 100 componentes. Se sabe que la cantidad de alumnos que han rendido los dos parciales de la materia son 83.
#Los índices de los arreglos identifican a un alumno a la vez, por ejemplo: notas1[34] y notas2[34] son el mismo alumno. Se requiere que en el arreglo prom se inserte (asignación) el promedio de las dos notas de cada alumno, y que luego el profesor pueda ver por pantalla el promedio de un alumno. PS - PY
#Por ejemplo: prom[50]



import random

notas1 = [random.randint(1, 10) for _ in range(100)]
notas2 = [random.randint(1, 10) for _ in range(100)]

prom = [0] * 100  # Arreglo de tamaño 100 para almacenar los promedios
cantidad_alumnos = 83

for i in range(cantidad_alumnos):
    promedio = (notas1[i] + notas2[i]) / 2
    prom[i] = promedio

indice_alumno = int(input("Ingrese el índice del alumno a consultar: "))
print("El promedio del alumno", indice_alumno, "es:", prom[indice_alumno])
