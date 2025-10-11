"""

1- Crear una función llamada mostrar_menu() que imprima por pantalla un menú simple con 3 opciones.
2- Crear una función llamada mostrar_edad(nombre, edad) que reciba un nombre y una edad, y los imprima en una frase personalizada.
3- Crear una función llamada calcular_precio_final(precio) que reciba el precio de un producto y retorne el precio con IVA (21%).

"""

# 1
def mostrar_menu():
    print("====== MENÚ PRINCIPAL ======")
    print("1. Ver edad")
    print("2. Calcular precio con IVA")
    print("3. Salir")
    print("============================")

# 2
def mostrar_edad(nombre, edad):
    print(f"Hola {nombre}, tienes {edad} años.")

# 3
def calcular_precio_final(precio):
    iva = precio * 0.21
    precio_final = precio + iva
    return precio_final

# ===========================
# Ejemplo de uso de funciones
# ===========================

# Mostramos el menú
mostrar_menu()

# Mostramos edad personalizada
mostrar_edad("Ana", 25)

# Calculamos precio con IVA
precio_base = 1000
print(f"El precio final con IVA es: {calcular_precio_final(precio_base)}")