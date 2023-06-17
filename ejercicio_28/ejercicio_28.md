## Consigna:

Se requiere de un algoritmo que lea un número y calcule la suma de los números que le anteceden al número leído, desde el 0 en adelante. Por ejemplo: si el usuario ingreso el número 5, el algoritmo deberá sumar el número 1, 2, 3, 4 y 5. **DF - PS - PY**

### Pseudocódigo

- **inicio**
    - ***escribir*** "Ingrese un número:"
    - ***leer*** numero desde el usuario
    - ***inicializar*** suma <-- 0

    - ***para cada*** i en el rango desde 0 hasta numero (inclusive):
        - ***incrementar*** suma <-- suma + i

    - ***escribir*** "La suma de los números anteriores a", numero, "es", suma
- **fin**
