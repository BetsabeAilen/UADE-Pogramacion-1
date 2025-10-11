"""
Trabajo Práctico n° 2 - Obligatorio
Tema: Recursividad
Alumno: Betsabe Ailen Rodriguez
Lu: 1221452

Descripción:
    Este programa implementa el método de multiplicación rusa utilizando funciones recursivas.
    El método consiste en dividir un número (A) sucesivamente entre 2 (ignorando los restos)
    y duplicar otro número (B) en cada paso, sumando los valores de B que correspondan a valores
    impares de A. El resultado final es la suma de dichos valores.

Entradas:
    - A: primer número a multiplicar (dividido sucesivamente por 2)
    - B: segundo número a multiplicar (multiplicado sucesivamente por 2)

Salidas:
    - Muestra una tabla con los valores intermedios de A y B
    - Muestra el resultado final de la multiplicación

Ejemplo:
    Ingrese A = 11, B = 33

    A       B       Sumandos
    11      33      33
    5       66      66
    2       132
    1       264     264

    Resultado: 363
"""


def generar_tabla(a, b):
    """
    Genera recursivamente la tabla del método ruso.

    Parámetros:
        a: número que se divide sucesivamente entre 2
        b: número que se multiplica sucesivamente por 2

    Retorna:
        Lista de tuplas con los valores intermedios (A, B)

    Caso base:
        - Si A o B son 0, retorna lista vacía
        - Si A es 1, retorna la última fila [(1, B)]
    """

    # Si alguno de los valores es 0, el resultado siempre será 0
    if a == 0 or b == 0:
        return []

    # Caso base: cuando A llega a 1, se detiene la recursión
    if a == 1:
        return [(a, b)]

    # Caso recursivo: guarda el par actual y llama a la función con A//2 y B*2
    return [(a, b)] + generar_tabla(a // 2, b * 2)


def calcular_resultado(filas):
    """
    Calcula recursivamente la suma de los valores B donde A es impar.

    Parámetros:
        filas: lista de pares (A, B) generada por generar_tabla()

    Retorna:
        Resultado de la multiplicación rusa
    """

    # Caso base: cuando la lista queda vacía
    if not filas:
        return 0

    # Toma la primera fila
    a, b = filas[0]

    # Si A es impar, se suma B; si no, se omite
    if a % 2 != 0:
        return b + calcular_resultado(filas[1:])
    else:
        return calcular_resultado(filas[1:])


def mostrar_tabla(filas):
    """
    Muestra en pantalla la tabla del método ruso con los sumandos.

    Parámetros:
        filas: lista de pares (A, B) a mostrar

    Retorna:
        None
    """

    # Si la lista está vacía, no hay multiplicación que mostrar
    if not filas:
        print("\nNo se realiza la multiplicación (uno de los valores es 0).")
        return

    # Encabezado de la tabla
    print("\nA\tB\tSumandos")

    # Recorre cada fila e imprime los valores
    for a, b in filas:
        if a % 2 != 0:
            print(f"{a}\t{b}\t{b}")  # Los A impares muestran el sumando
        else:
            print(f"{a}\t{b}\t")     # Los A pares no suman


def pedir_entero_valido(mensaje):
    """
    Solicita al usuario un número entero no negativo y valida su entrada.

    Parámetros:
        mensaje: texto que se muestra al usuario

    Retorna:
        Número entero válido ingresado por el usuario
    """

    while True:
        try:
            valor = int(input(mensaje))  # Intenta convertir a entero

            if valor < 0:
                print("Error: El número debe ser mayor o igual a 0. Intente de nuevo.")
            else:
                return valor

        except ValueError:
            print("Error: Debe ingresar un número entero válido. Intente de nuevo.")


def multiplicacion_rusa():
    """
    Función principal del programa.
    Gestiona la entrada de datos, la generación de la tabla, el cálculo del resultado
    y la visualización de la información.
    """

    print("=== Multiplicación Rusa ===\n")

    # Solicitar valores al usuario
    a = pedir_entero_valido("Ingrese el valor de A: ")
    b = pedir_entero_valido("Ingrese el valor de B: ")

    # Generar tabla del método ruso
    filas = generar_tabla(a, b)

    # Mostrar tabla
    mostrar_tabla(filas)

    # Calcular e imprimir resultado final
    resultado = calcular_resultado(filas)
    print(f"\nResultado: {resultado}")


# --- Punto de entrada del programa ---
if __name__ == "__main__":
    multiplicacion_rusa()

