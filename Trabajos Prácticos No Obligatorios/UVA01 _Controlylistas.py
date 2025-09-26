"""
Crear un programa que combine dos listas en un recorrido sucesivo de sus índices en una tercera.
En caso de que una de las listas tenga más elementos que la otra, dichos elementos se deben sumar al final de la nueva lista. Ejemplo:

Lista1 = ["Hola", "nombre", "Oliver", "García"] 

Lista2 = ["mi", "es"] 

Resultado esperado: Lista resultado: ['Hola', 'mi', 'nombre', 'es', 'Oliver', 'García'] <module>
"""

lista1 = ["Hola", "nombre"]
lista2 = ["mi", "es", "Oliver", "García"]

resultado = []  # lista donde vamos a guardar el resultado combinado

# Elegimos la longitud de la lista más larga
if len(lista1) > len(lista2):
    largo = len(lista1)
else:
    largo = len(lista2)
    
# Recorremos todos los índices posibles
for i in range(largo):
    # Si la lista1 tiene un elemento en el índice i, lo agregamos, lo mismo para la lista2
    if i < len(lista1):
        resultado.append(lista1[i])
    if i < len(lista2):
        resultado.append(lista2[i])

# Mostramos la lista resultante
print(resultado)
# Salida esperada: ['Hola', 'mi', 'nombre', 'es', 'Oliver', 'García']


