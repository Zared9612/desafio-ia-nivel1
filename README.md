HEAD
# Desafío de IA - Nivel 1

##  Objetivo
Explorar el uso de herramientas de IA para resolver un problema de programación y comparar resultados con y sin IA.

##  Descripción del problema
Crear un programa en Python que elimine los elementos duplicados de una lista.

##  Código

```python
def eliminar_duplicados(lista):
    resultado = []
    for elemento in lista:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado

print(eliminar_duplicados([1,2,2,3,4,4,5]))

# desafio-ia-nivel1
“Eliminación de duplicados”

