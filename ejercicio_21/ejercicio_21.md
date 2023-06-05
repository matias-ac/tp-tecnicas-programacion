## Consigna:

Se necesita de un algoritmo que calcule la cantidad de dinero que deberá 
pagar un cliente, teniendo en cuenta el monto total de la compra. 
Si el monto de la compra es superior a los $5.000 y el cliente paga en 
efectivo se le debe aplicar un descuento del 15%, si la compra es mayor 
a $5.000 y paga con tarjeta se le debe aplicar un descuento del 10%, si 
la compra es mayor a $2.000 se le debe aplicar un descuento del 10% y si 
es menor no posee descuento.

### Pseudocódigo

ingresar monto_compra
si monto_compra > 5000
  si tipo_pago == efectivo
  aplicar 15% de descuento


<!-- - **inicio**
    - ***inicializar*** numero <-- entero
    - ***escribir*** 'Ingrese un número'
    - ***guardar datos en variables*** numero
    - ***evaluar condición*** numero mod 2 = 0
      - ***si es verdad*** 
        - ***escribir*** 'Es par'
      - ***si no***
        - ***escribir*** 'No es par'
- **fin** -->


### Diagrama de Flujo

```mermaid
flowchart TD
    inicio([inicio_diagrama]) --> 
    fin([fin_diagrama])
```
