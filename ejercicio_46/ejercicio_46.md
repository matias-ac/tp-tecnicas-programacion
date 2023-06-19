## Consigna:

Se requiere de un algoritmo que lea los 250.000 votos de los 3 candidatos a intendente de la ciudad. Luego informar el dato del candidato ganador y los porcentajes de este candidato y los demás. (Función Aleatorio devuelve un numero en un rango definido, en este caso del 1 al 3, Ejemplo: Aleatorio(1,3) así defino la función para el seudocódigo). **DF - PS - PY**

### Pseudocódigo

- **inicio**
    - ***definir función*** Aleatorio(inicio, fin)
        - ***retornar*** número aleatorio en el rango [inicio, fin]

    - ***definir variables*** votos_candidato1, votos_candidato2, votos_candidato3 <-- 0

    - ***para cada*** i en el rango desde 1 hasta 250000:
        - ***definir variable*** voto <-- llamada a la función Aleatorio(1, 3)
        
        - ***si*** voto es igual a 1:
            - ***incrementar*** votos_candidato1
        - ***sino si*** voto es igual a 2:
            - ***incrementar*** votos_candidato2
        - ***sino***:
            - ***incrementar*** votos_candidato3

    - ***calcular*** porcentaje_candidato1 <-- (votos_candidato1 / 250000) * 100
    - ***calcular*** porcentaje_candidato2 <-- (votos_candidato2 / 250000) * 100
    - ***calcular*** porcentaje_candidato3 <-- (votos_candidato3 / 250000) * 100

    - ***si*** votos_candidato1 > votos_candidato2 y votos_candidato1 > votos_candidato3:
        - ***escribir*** "El candidato ganador es el candidato 1"
    - ***sino si*** votos_candidato2 > votos_candidato1 y votos_candidato2 > votos_candidato3:
        - ***escribir*** "El candidato ganador es el candidato 2"
    - ***sino***:
        - ***escribir*** "El candidato ganador es el candidato 3"

    - ***escribir*** "Porcentaje de votos del candidato 1:", porcentaje_candidato1, "%"
    - ***escribir*** "Porcentaje de votos del candidato 2:", porcentaje_candidato2, "%"
    - ***escribir*** "Porcentaje de votos del candidato 3:", porcentaje_candidato3, "%"
- **fin**

### Diagrama de Flujo

```mermaid
flowchart TD
    
```