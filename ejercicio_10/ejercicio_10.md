## Consigna:

Se necesita de un algoritmo que calcule la cantidad de dinero que deberá pagar un cliente, teniendo en
cuenta el monto total de la compra y que la tienda ofrece un descuento del 15%. DF – PS - PY

### Pseudocódigo

- **inicio**
    - ***inicializar*** monto_compra
    - ***escribir***'Ingrese el monto de la compra'
    - ***guardar datos en variables*** monto_compra
    - ***guardar datos en variables*** descuento <-- monto_compra * 0.15
    - ***guardar datos en variables*** precio_total <-- monto_compra - descuento
    - ***hacer*** precio_total <-- monto_compra - descuento
    - ***escribir*** 'El monto total con descuento es de: ' + precio_total
- **fin**

### Diagrama de Flujo

```mermaid
flowchart TD
    inicio([inicio_diagrama]) --> inicializar[monto_compra]
    inicializar --> escribir[\'Ingrese el monto de la compra'/]
    escribir --> guardarDatosEnVariables[monto_compra]
    
```

    