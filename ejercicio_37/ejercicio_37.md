# Consigna:

Se requiere de un algoritmo que permita ingresar los registros de un censo hasta que el censista indique que ya ha cargado todos los resultados. Cuando esto ocurra, se deberá informar cantidad de personas censadas, el promedio de edad de ellos y cuantas de estas personas cuentan con internet en sus hogares. **DF - PS - PY**

### Pseudocódigo

- **inicio**
    - ***inicializar*** personas_censadas, suma_edades, personas_con_internet <-- 0

    - ***mientras*** Verdadero:
        - ***escribir*** "¿Desea ingresar un nuevo registro? (s/n):"
        - ***leer*** respuesta desde el usuario
        - ***si*** respuesta en minúsculas es igual a "n":
            - ***romper el bucle***
        
        - ***escribir*** "Ingrese la edad de la persona:"
        - ***leer*** edad desde el usuario
        - ***incrementar*** suma_edades <-- suma_edades + edad
        - ***incrementar*** personas_censadas

        - ***escribir*** "¿Tiene acceso a Internet en su hogar? (s/n):"
        - ***leer*** tiene_internet desde el usuario
        - ***si*** tiene_internet en minúsculas es igual a "s":
            - ***incrementar*** personas_con_internet

    - ***calcular*** promedio_edad <-- suma_edades / personas_censadas

    - ***escribir*** "Cantidad de personas censadas:", personas_censadas
    - ***escribir*** "Promedio de edad:", promedio_edad
    - ***escribir*** "Cantidad de personas con acceso a Internet:", personas_con_internet
- **fin**

### Diagrama de Flujo

```mermaid
flowchart TD
    
```