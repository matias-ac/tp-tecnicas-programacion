## Consigna

Se requiere un algoritmo que solicite ingresar:

- ***a.*** Importe de ventas de refacciones.

- ***b.*** Importe de ventas de servicio.

- ***c.*** Importe de ventas de autos y camiones.

Calcule el importe TOTAL sumando los tres importes anteriores y el promedio de ventas (TOTAL / 3) y muestre al usuario los resultados de este cálculo. Si el promedio de ventas es mayor o igual a $50.000 deberá mostrar el mensaje: “Se alcanzó el objetivo” de lo contrario deberá mostrar el mensaje “Buscar nuevas estrategias de ventas”. **DF - PS - PY**

### Pseudocódigo

- **inicio**
    - ***escribir*** "Ingrese el importe de ventas de refacciones:"
    - ***leer*** importe_ventas_refacciones desde el usuario
    - ***escribir*** "Ingrese el importe de ventas de servicio:"
    - ***leer*** importe_ventas_servicio desde el usuario
    - ***escribir*** "Ingrese el importe de ventas de autos y camiones:"
    - ***leer*** importe_ventas_autos_camiones desde el usuario

    - ***calcular*** importe_total_ventas <-- importe_ventas_refacciones + importe_ventas_servicio + importe_ventas_autos_camiones
    - ***calcular*** promedio_ventas <-- importe_total_ventas / 3

    - ***si*** promedio_ventas >= 50000:
        - ***escribir*** "Se alcanzó el objetivo"
    - ***sino***:
        - ***escribir*** "Buscar nuevas estrategias de ventas"
- **fin**

