## Consigna:

Teniendo en cuenta las estructuras del ejercicio 47, hay que eliminar a un alumno que reprobó la cursada. Solamente hacer la lógica para un sólo arreglo. PS - PY

### Pseudocódigo

- **inicio**
    - ***definir variables*** notas, prom <-- arreglos de tamaño 100
    - ***definir variable*** cantidad_alumnos <-- 83

    - ***para cada*** i en el rango desde 0 hasta cantidad_alumnos - 1:
        - ***definir variable*** promedio <-- (notas[i][0] + notas[i][1]) / 2
        - ***asignar*** prom[i] <-- promedio

    - ***escribir*** "Ingrese el índice del alumno a eliminar:"
    - ***leer*** indice_alumno desde el usuario

    - ***eliminar*** el alumno en la posición indice_alumno en las listas notas y prom

    - ***escribir*** "El alumno ha sido eliminado."

    - ***escribir*** "Ingrese el índice del alumno a consultar:"
    - ***leer*** indice_alumno desde el usuario

    - ***escribir*** "El promedio del alumno", indice_alumno, "es:", prom[indice_alumno]
- **fin**

