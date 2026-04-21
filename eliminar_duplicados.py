def eliminar_duplicados(lista):
    resultado = []
    for elemento in lista:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado

# Prueba
print(eliminar_duplicados([1,2,2,3,4,4,5]))