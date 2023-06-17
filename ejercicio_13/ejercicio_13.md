## Consigna:

Se requiere un algoritmo que calcule el monto a abonar por el servicio de luz eléctrica. Para ello, se deberá ingresar el valor anterior del medidor y el valor actual seguidamente se deberá calcular el total de la factura mensual, considerando que cada Kw cuesta $125.60. **DF - PS - PY**

### Pseudocódigo

- **inicio**
    - ***escribir*** "Ingrese el valor anterior del medidor:"
    - ***leer*** valor_anterior desde el usuario
    - ***escribir*** "Ingrese el valor actual del medidor:"
    - ***leer*** valor_actual desde el usuario

    - ***calcular*** consumo <-- valor_actual - valor_anterior
    - ***definir*** costo_por_kw <-- 125.60
    - ***calcular*** total_factura <-- consumo * costo_por_kw

    - ***escribir*** "El monto a abonar por el servicio de luz eléctrica es de: $", total_factura
- **fin**


