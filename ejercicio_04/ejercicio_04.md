## Consigna:

Escribir un algoritmo que permita al usuario ingresar dos números (el 1er numero es el radicando y el 2do numero es el indice) para calcular la raiz y luego le muestre al usuario el resultado de este calculo. Ejemplo: √25 = 5 (raiz cuadrada de 25, es igual a 5, se debera permitir al usuario ingresar el 25 y el 2 que actuara de indice) **DF - PS**

### Pseudocódigo

-**inicio**
    - ***inicializar*** radicando,indice <-- enteros
    - ***escribir*** 'Ingrese un radicando y un indice'
    - ***guardar datos en variables*** radicando,indice
    - ***hacer***  resultado_raiz <-- radicando ** (1/indice)
    - ***escribir*** resultado_raiz
-**fin**


### Diagrama de Flujo

```mermaid
flowchart TD
    inicio([inicio_diagrama]) --> inicializar[radicando, indice <-- enteros]
    inicializar --> escribirMsje[\'Ingrese un radicando y un indice'/]
    escribirMsje --> guardarDatosEnVariables[/radicando, indice/]
    guardarDatosEnVariables --> hacerResultado[resultado_raiz <-- radicando ** 1/indice]
    hacerResultado --> escribirResultado[\resultado_raiz/]
    escribirResultado --> fin([fin_diagrama])
```