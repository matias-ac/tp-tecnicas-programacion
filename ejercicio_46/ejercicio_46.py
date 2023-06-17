# Se requiere de un algoritmo que lea los 250.000 votos de los 3 candidatos a intendente de la ciudad. Luego informar el dato del candidato ganador y los porcentajes de este candidato y los demás. (Función Aleatorio devuelve un numero en un rango definido, en este caso del 1 al 3, Ejemplo: Aleatorio(1,3) así defino la función para el seudocódigo). DF - PS - PY

import random

def Aleatorio(inicio, fin):
    return random.randint(inicio, fin)

votos_candidato1 = 0
votos_candidato2 = 0
votos_candidato3 = 0

for i in range(1, 250001):
    voto = Aleatorio(1, 3)
    
    if voto == 1:
        votos_candidato1 += 1
    elif voto == 2:
        votos_candidato2 += 1
    else:
        votos_candidato3 += 1

porcentaje_candidato1 = (votos_candidato1 / 250000) * 100
porcentaje_candidato2 = (votos_candidato2 / 250000) * 100
porcentaje_candidato3 = (votos_candidato3 / 250000) * 100

if votos_candidato1 > votos_candidato2 and votos_candidato1 > votos_candidato3:
    print("El candidato ganador es el candidato 1")
elif votos_candidato2 > votos_candidato1 and votos_candidato2 > votos_candidato3:
    print("El candidato ganador es el candidato 2")
else:
    print("El candidato ganador es el candidato 3")

print("Porcentaje de votos del candidato 1:", porcentaje_candidato1, "%")
print("Porcentaje de votos del candidato 2:", porcentaje_candidato2, "%")
print("Porcentaje de votos del candidato 3:", porcentaje_candidato3, "%")

