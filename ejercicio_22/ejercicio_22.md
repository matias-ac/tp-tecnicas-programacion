## Consigna:

Se requiere un algoritmo que calcule el sueldo neto de un trabajador. Para ello, el algoritmo debe admitir el ingreso del monto a cobrar por horas y el total de horas trabajadas. Si el empleado trabajo más de 160 horas mensuales se deben considerar la diferencia como horas extras y el monto por hora deberá ser el doble del valor ingresado en un inicio. DF - PS - PY

### Pseudocódigo

- **inicio**
    - ***función*** calcularSueldoNeto():
        - ***escribir*** "Ingrese el monto a cobrar por hora:"
        - ***leer*** monto_por_hora desde el usuario
        - ***escribir*** "Ingrese el total de horas trabajadas:"
        - ***leer*** total_horas_trabajadas desde el usuario

        - ***calcular*** horas_extras <-- máximo(total_horas_trabajadas - 160, 0)
        - ***calcular*** valor_horas_extra <-- monto_por_hora * 2
        - ***calcular*** total_horas_extra <-- valor_horas_extra * horas_extras

        - ***calcular*** sueldo_normal <-- monto_por_hora * 160
        - ***calcular*** sueldo_total_extra <-- sueldo_normal + total_horas_extra

        - ***si*** total_horas_trabajadas < 160:
            - ***escribir*** "El sueldo total es: $", sueldo_normal
        - ***sino***:
            - ***escribir*** "El sueldo total es: $", sueldo_total_extra

    - ***llamar*** calcularSueldoNeto()
- **fin**
