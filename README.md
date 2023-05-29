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

`variable <--expresión o valor`


**Para la estructura selectiva *SI ENTONCES* se utiliza el símbolo:**
```mermaid
flowchart TD
    siEntonces{CONDICION}
    siEntonces -->|SI| C[UNA COSA]
    siEntonces -->|NO| D[OTRA COSA]
```

****