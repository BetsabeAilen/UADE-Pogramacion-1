"""

1- Matriz que contenga 3 filas con 2 alumnos cada una. Recorrer la matriz y mostrar los nombres de todos los alumnos.
2- Matriz 3x3 que contenga los goles anotados por cada jugador en 3 partidos. Luego, calcular y mostrar la suma total de goles de cada jugador (suma por fila) y el total global.
3- Matriz 4x4 con las notas de 4 alumnos en 4 materias. Calcular el promedio de notas de cada alumno y determinar si aprobó 

"""

# 1
alumnos = [
    ["Ana", "Juan"],
    ["Pedro", "Lucía"],
    ["Sofía", "Miguel"]
]

print("Nombres de todos los alumnos:")
for i in range(3):         # 3 filas
    for j in range(2):     # 2 alumnos por fila
        print(alumnos[i][j])

print("\n" + "="*40 + "\n")

# 2
goles = [
    [2, 1, 0],
    [0, 3, 1],
    [1, 0, 2]
]

print("Suma de goles por jugador:")
total_global = 0
for i in range(3):              # 3 jugadores
    suma_jugador = 0
    for j in range(3):          # 3 partidos
        suma_jugador += goles[i][j]
    total_global += suma_jugador
    print(f"Jugador {i+1}: {suma_jugador} goles")
print(f"Total global de goles: {total_global}")

print("\n" + "="*40 + "\n")

# 3
notas = [
    [7, 8, 6, 5],
    [5, 6, 4, 6],
    [9, 8, 10, 9],
    [6, 5, 7, 6]
]

print("Promedio de notas y aprobación:")
for i in range(4):              # 4 alumnos
    suma = 0
    for j in range(4):          # 4 materias
        suma += notas[i][j]
    promedio = suma / 4
    estado = "Aprobó" if promedio >= 6 else "No aprobó"
    print(f"Alumno {i+1}: Promedio = {promedio:.2f} - {estado}")