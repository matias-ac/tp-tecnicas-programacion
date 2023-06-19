## Consigna:

Se requiere de un algoritmo que permita el ingreso de las edades de un grupo de personas. Una vez cargados todos estos valores informar el promedio de sus edades. **DF - PS - PY**

### Pseudocódigo

- **inicio**
    - ***escribir*** "Ingrese la cantidad de personas:"
    - ***leer*** cantidad_personas desde el usuario
    - ***inicializar*** edades como una lista vacía

    - ***para cada*** i en el rango desde 0 hasta cantidad_personas - 1:
        - ***escribir*** "Ingrese la edad de la persona", i + 1, ":"
        - ***leer*** edad desde el usuario
        - ***agregar*** edad a la lista edades

    - ***calcular*** promedio <-- suma de los elementos de edades dividido por cantidad_personas

    - ***escribir*** "El promedio de edades es:", promedio
- **fin**

### Diagrama de Flujo

```mermaid
flowchart TD
    
```