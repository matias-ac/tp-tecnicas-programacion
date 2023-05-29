# Ejercicios:

**Mati**: 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45

**Sebas**: 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40, 43, 46 

**Cami**: 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41, 44, 47

# Símbolos

**Para el *INICIO* y *FIN* del diagrama de flujo se utiliza el símbolo:**
```mermaid
flowchart TD
    inicio([INICIO]) --> fin([FIN])
```

**Para *LECTURA* se utiliza el símbolo:**
```mermaid
flowchart LR
    lectura[/LECTURA/]
```

**Para realizar un *PROCESO* se utiliza el símbolo:**
```mermaid
flowchart LR
    proceso[PROCESO]
```

**Para *ESCRITURA* se utiliza el símbolo:**
```mermaid
flowchart LR
    escritura[\ESCRITURA/]
```

**Para asignar una expresión o valor a una variable, se utiliza un *BLOQUE DE ASIGNACIÓN*:**

```
variable <--expresión o valor
```

**Para la estructura selectiva *SI ENTONCES* se utiliza el símbolo:**
```mermaid
flowchart TD
    siEntonces{CONDICION}
    siEntonces -->|SI| C[UNA COSA]
    siEntonces -->|NO| D[OTRA COSA]
```

**Para la estructura selectiva *SI MULTIPLE* se utiliza el símbolo:**
```mermaid
flowchart TD
    siMultiple{{SELECTOR}}
    siMultiple --> caso_1[Caso 1]
    siMultiple --> caso_2[Caso 2]
    siMultiple --> caso_3[Caso 3]
    siMultiple --> caso_4[Caso 4]

```