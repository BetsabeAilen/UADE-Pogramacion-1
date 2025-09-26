"""
Trabajo Práctico n° 1 - Obligatorio
Tema: Matrices
Alumno: Betsabe Ailen Rodriguez
Lu: 1221452

Resumen:

El ejercicio consiste en programar en Python el juego “Tesoro Escondido”, donde el jugador debe adivinar la ubicación de un tesoro en un tablero cuadrado N x N.

El juego requiere:
1. Pedir al usuario el tamaño del tablero y validar que sea un entero positivo.
2. Crear el tablero vacío con crearTablero(n).
3. Colocar el tesoro aleatoriamente con colocarTesoro(tablero).
4. Pedir al jugador coordenadas de fila y columna para buscar el tesoro.
5. Usar un bucle iterativo para verificar si se encontró el tesoro, mostrando mensajes de éxito o de reintento.
6. Llevar un conteo de intentos y mostrarlo al finalizar el juego.

"""
import random

def crearTablero(dimension):
    """
    Crea un tablero vacío de tamaño dimension x dimension.
    Cada celda se inicializa con un espacio en blanco.
    
    Parámetros:
        dimension (int): Tamaño del tablero (N).
        
    Retorna:
        list: Matriz bidimensional representando el tablero.
    """
    tablero = []
    for fila in range(dimension):
        fila_tablero = []
        for columna in range(dimension):
            fila_tablero.append(' ')
        tablero.append(fila_tablero)
    return tablero


def colocarTesoro(tablero):
    """
    Coloca un tesoro en una posición aleatoria del tablero.
    El tesoro se marca con el carácter "*".
    
    Parámetros:
        tablero (list): Matriz bidimensional del juego.
    
    Retorna:
        tuple: Coordenadas (fila, columna) donde se colocó el tesoro,
               para poder verificar los intentos del jugador.
    """
    dimension = len(tablero)
    fila_tesoro = random.randint(0, dimension - 1)
    columna_tesoro = random.randint(0, dimension - 1)
    tablero[fila_tesoro][columna_tesoro] = "*"
    return (fila_tesoro, columna_tesoro)


def esEnteroPositivo(cadena):
    """
    Verifica si una cadena representa un número entero positivo.
    Se descartan cadenas vacías y cualquier carácter no numérico.
    
    Parámetros:
        cadena (str): Cadena ingresada por el usuario.
    
    Retorna:
        bool: True si la cadena corresponde a un entero > 0,
              False en caso contrario.
    """
    if cadena == "":
        return False
    for caracter in cadena:
        if caracter < '0' or caracter > '9':
            return False
    return int(cadena) > 0


def mostrarTablero(tablero):
    """
    Muestra en pantalla el tablero de juego con formato de matriz.
    
    Parámetros:
        tablero (list): Matriz del juego.
    """
    for fila in tablero:
        for elemento in fila:
            print(f"[{elemento}]", end=" ")
        print()


def jugarTesoroEscondido():
    """
    Programa principal del juego Tesoro Escondido.
    Flujo:
      1. Solicita al usuario el tamaño del tablero (N x N).
      2. Crea el tablero y coloca un tesoro en una posición aleatoria.
      3. El jugador ingresa coordenadas de fila y columna hasta encontrar el tesoro.
      4. Se validan los ingresos para que estén dentro del rango.
      5. Se cuenta el número de intentos hasta el acierto.
    """
    print("¡Bienvenido al juego del Tesoro Escondido!")
    
    # Solicitar tamaño del tablero con validación
    print("\nIngrese el tamaño del tablero (N x N)")
    while True:
        dimension_tablero = input("N: ")
        if esEnteroPositivo(dimension_tablero):
            dimension_tablero = int(dimension_tablero)
            break
        print("\nPor favor ingrese un número entero mayor que cero.")
    
    # Crear tablero y colocar tesoro
    tablero = crearTablero(dimension_tablero)
    fila_tesoro, columna_tesoro = colocarTesoro(tablero)
    
    # Inicializar el contador de intentos en 0
    intentos = 0
    
    print(f"\nTablero de {dimension_tablero}x{dimension_tablero} creado. ¡Busca el tesoro!")
    print(f"Las filas y columnas se numeran desde 0 hasta {dimension_tablero - 1}")
    
    # Bucle principal del juego
    while True:
        intentos += 1
        print(f"\nIntento #{intentos}")
        
        fila_usuario = int(input("Ingrese la fila: "))
        columna_usuario = int(input("Ingrese la columna: "))
        
        # Verificar que la posición ingresada esté dentro del tablero
        if (0 <= fila_usuario < dimension_tablero) and (0 <= columna_usuario < dimension_tablero):
            # Comparar con las coordenadas del tesoro
            if fila_usuario == fila_tesoro and columna_usuario == columna_tesoro:
                print("\n¡Felicitaciones! Has encontrado el tesoro.")
                mostrarTablero(tablero)
                break
            else:
                print("**Inténtalo de nuevo!**")
        else:
            print(f"X Por favor ingrese números válidos entre 0 y {dimension_tablero - 1}")
    
    print("\nTotal de intentos realizados:", intentos)


# Iniciar el juego
jugarTesoroEscondido()