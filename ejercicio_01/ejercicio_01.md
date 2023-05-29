## Consigna:

Escribir un algoritmo que permita al usuario ingresar 2 números y luego le indique el resultado de la suma de esos dos números.

### Pseudocódigo

- **inicio**
    <!-- - ***escribir*** 'Ingrese dos números enteros' -->
    - ***leer*** numero_1, numero_2
    - ***hacer*** resultado_suma <-- numero_1 + numero_2
    - ***escribir*** resultado_suma
- **fin**


### Diagrama de Flujo

```mermaid
flowchart TD
    inicio([inicio]) --> escribir[\'Ingrese dos números enteros'/]
    escribir --> leer[/numero_1, numero_2/]
    leer --> resultado[resultado_suma <-- numero_1 + numero_2]
    resultado --> escribirResultado[\resultado_suma/]
    escribirResultado --> fin([fin])
```
