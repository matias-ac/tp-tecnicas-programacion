## Consigna:

7. Escribir un programa que lea de teclado la marca y modelo de un auto e imprima en pantalla el modelo y la marca (orden invertido a lo que se lee). DF - PS

### Pseudocódigo

- **inicio**
    - ***escribir*** 'Ingrese marca y modelo del auto'
    - ***leer*** marca desde el usuario
    - ***leer*** modelo desde el usuario
    - ***escribir*** 'El modelo del auto es:', modelo, 'y la marca es:', marca
- **fin**

```mermaid
flowchart TD
    inicio([INICIO]) --> escribirConsultaMarca["Escribir 'Ingrese la marca del auto'"]
    escribirConsultaMarca --> leerMarca["Leer marca desde el usuario"]
    leerMarca --> escribirConsultaModelo["Escribir 'Ingrese el modelo del auto'"]
    escribirConsultaModelo --> leerModelo["Leer modelo desde el usuario"]
    leerModelo --> escribirResultado["Escribir 'El modelo del auto es:', modelo, 'y la marca es:', marca"]
    escribirResultado --> fin([FIN])
```