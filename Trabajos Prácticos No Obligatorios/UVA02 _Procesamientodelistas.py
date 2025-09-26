"""
Actividad:
Desarrolle las siguientes funciones que permitan resolver las problemáticas planteadas.
En cada una de ellas, se espera recibir como parámetro, al menos una lista de valores numéricos, del que no se conoce su longitud total:

doble(lista). Debe retornar una lista con la multiplicación de cada valor por dos, es decir, una lista con el doble de cada elemento.

cantidadEntre(lista, desde, hasta). Retorna la cantidad de valores que se encuentran en la lista, de acuerdo con el rango de parámetros
                                    recibidos (desde y hasta; inclusive ambos).

cantidadNegativos(lista). Retorna la cantidad de valores negativos existentes en la lista.  

promedio(lista). Debe imprimir (no retornar) en pantalla el contenido de toda la lista y, al final, el promedio de valores de esta.
                 No utilice funciones de agregación para obtener el resultado del promedio.
"""

def doble(lista):
    resultado = []
    for valor in lista:
        resultado.append(valor*2)
    return resultado

def cantidadEntre(lista, desde, hasta):
    contador = 0
    for valor in lista:
        if valor >= desde and valor <= hasta:
            contador += 1
    return contador

def cantidadNegativos(lista):
    contador = 0
    for valor in lista:
        if valor < 0:
            contador += 1
    return contador

def promedio(lista):
    if len(lista) == 0:
        print("La lista está vacía, no se puede calcular promedio.")
    else:
        suma = 0
        for i in range(len(lista)):
            print(i, "-->", lista[i])
            suma += lista[i]
        prom = suma/len(lista)
        print("El promedio total de la lista es:", prom)

def main():
    lista = [1, 1, 2, 3, 5]
    print("doble(", lista,") --> ", doble(lista))
    print("cantidadEntre(", lista,", 3, 11) --> ",
    cantidadEntre(lista, 3, 11))
    print("cantidadNegativos(", lista,") --> ",
    cantidadNegativos(lista))
    print("promedio(", lista,") --> ")
    promedio(lista)

main()