## Consigna:

Se necesita de un algoritmo que calcule la cantidad de dinero que deberá 
pagar un cliente, teniendo en cuenta el monto total de la compra. 
Si el monto de la compra es superior a los $5.000 y el cliente paga en 
efectivo se le debe aplicar un descuento del 15%, si la compra es mayor 
a $5.000 y paga con tarjeta se le debe aplicar un descuento del 10%, si 
la compra es mayor a $2.000 se le debe aplicar un descuento del 10% y si 
es menor no posee descuento.

### Pseudocódigo

- **INICIO**
    - ***INICIALIZAR*** monto_compra <-- float
    - ***INICIALIZAR*** tarjeta <-- entero
    - ***escribir*** 'Ingrese monto de la compra'
    - ***guardar*** monto_compra
    - ***evaluar primera condición*** monto_compra <= 2000
      - ***si es verdad*** 
        - ***escribir*** 'Deberá pagar: $', monto_compra
      - ***si no***
        - ***evaluar segunda condición*** monto_compra <= 5000
          - ***si es verdad***
            - ***hacer*** monto_compra <-- monto_compra * 0.9
            - ***escribir*** 'Deberá pagar: $', monto_compra
          - ***si no***
            - ***escribir*** 'Ingrese 1 si paga con tarjeta'
            - ***guardar*** tarjeta
            - ***evaluar tercera condición*** tarjeta = 1
              - ***si es verdad***
                - ***hacer*** monto_compra <-- monto_compra * 0.9
                - ***escribir*** 'Deberá pagar: $', monto_compra
              - ***si no***
                - ***hacer*** monto_compra <-- monto_compra * 0.85
                - ***escribir*** 'Deberá pagar: $', monto_compra
- **fin**


### Diagrama de Flujo

```mermaid
flowchart TD
    inicio([inicio_diagrama]) -->
    inicializarMonto[monto_compra <-- float] -->
    inicializarTarjeta[tarjeta <-- entero] -->
    escribir[\"
      'Ingrese monto de la compra'
    "/] -->
    guardarEnVariable[/"
      monto_compra
    "/] -->
    primeraCondicion{"
      monto_compra <= 2000
    "}
      primeraCondicion -->
      |SI| mensaje1[\'Deberá pagar: $', monto_compra/]
          --> fin([fin_diagrama])
      primeraCondicion -->
      |NO| segundaCondicion{"
             monto_compra <= 5000
           "}
             segundaCondicion -->
             |SI| descuento1["
                    monto_compra <-- monto_compra * 0.9
                  "] --> 
                  mensaje2[\'Deberá pagar: $', monto_compra/] -->
                  fin([fin_diagrama])
             segundaCondicion -->
             |NO| escribir2[\"
                    'Ingrese 1 si paga con tarjeta'
                  "/] -->
                  guardarEnTarjeta[/tarjeta/] -->
                  terceraCondicion{"
                    tarjeta = 1
                  "}
                    terceraCondicion -->
                    |SI| descuento2["
                           monto_compra <-- monto_compra * 0.9
                         "] -->
                         mensaje3[\'Deberá pagar: $', monto_compra/] -->
                         fin([fin_diagrama])
                    terceraCondicion -->
                    |NO| descuento3["
                           monto_compra <-- monto_compra * 0.85
                         "] -->
                         mensaje4[\'Deberá pagar: $', monto_compra/] -->
    fin([fin_diagrama])
```
