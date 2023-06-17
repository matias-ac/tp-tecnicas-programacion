## Consigna:

Se tienen 3 arreglos (desordenados) notas1, notas2 y prom, cada arreglo tiene un tamaño de 100 componentes. Se sabe que la cantidad de alumnos que han rendido los dos parciales de la materia son 83.
Los índices de los arreglos identifican a un alumno a la vez, por ejemplo: notas1[34] y notas2[34] son el mismo alumno. Se requiere que en el arreglo prom se inserte (asignación) el promedio de las dos notas de cada alumno, y que luego el profesor pueda ver por pantalla el promedio de un alumno. PS - PY
Por ejemplo: prom[50]

### Pseudocódigo

- **inicio**
    - ***importar*** biblioteca random
    
    - ***definir variables*** notas1, notas2, prom <-- arreglos de tamaño 100
    - ***definir variable*** cantidad_alumnos <-- 83

    - ***para cada*** i en el rango desde 0 hasta cantidad_alumnos - 1:
        - ***definir variable*** promedio <-- (notas1[i] + notas2[i]) / 2
        - ***asignar*** prom[i] <-- promedio

    - ***escribir*** "Ingrese el índice del alumno a consultar:"
    - ***leer*** indice_alumno desde el usuario

    - ***escribir*** "El promedio del alumno", indice_alumno, "es:", prom[indice_alumno]
- **fin**


