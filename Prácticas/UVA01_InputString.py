# ====================================
# 1. Usando input() directamente
# ====================================
nombre = input("¿Cómo te llamas? ")
edad = input("¿Cuántos años tienes? ")
print("Hola", nombre, "tienes", edad, "años.")

# --- Versión con ancho fijo ---
print("Hola", f"{nombre:<10}", "tienes", f"{edad:>5}", "años.")

# ====================================
# 2. Usando f-strings
# ====================================
nombre = input("¿Cómo te llamas? ")
edad = input("¿Cuántos años tienes? ")
print(f"Hola {nombre}, tienes {edad} años.")

# --- Versión con ancho fijo ---
print(f"Hola {nombre:<10}, tienes {edad:>5} años.")   # nombre izq., edad der.
print(f"Hola {nombre:^10}, tienes {edad:^5} años.")   # ambos centrados
print(f"Hola {nombre:>10}, tienes {edad:<5} años.")   # nombre der., edad izq.

# ====================================
# 3. Usando .format()
# ====================================
nombre = input("¿Cómo te llamas? ")
edad = input("¿Cuántos años tienes? ")
print("Hola {}, tienes {} años.".format(nombre, edad))

# --- Versión con ancho fijo ---
print("Hola {0:<10}, tienes {1:>5} años.".format(nombre, edad))
print("Hola {0:^10}, tienes {1:^5} años.".format(nombre, edad))
print("Hola {0:>10}, tienes {1:<5} años.".format(nombre, edad))

# ====================================
# 4. Usando concatenación de strings
# ====================================
nombre = input("¿Cómo te llamas? ")
edad = input("¿Cuántos años tienes? ")
print("Hola " + nombre + ", tienes " + edad + " años.")

# --- Versión con ancho fijo ---
# Usamos f-strings dentro de la concatenación para aplicar el formato
print("Hola " + f"{nombre:<10}" + ", tienes " + f"{edad:>5}" + " años.")

# ====================================
# 5. Usando input() en una sola línea
# ====================================
print(f"Hola {input('¿Cómo te llamas? ')}, tienes {input('¿Cuántos años tienes? ')} años.")

# --- Versión con ancho fijo ---
print(f"Hola {input('¿Cómo te llamas? '):<10}, tienes {input('¿Cuántos años tienes? '):>5} años.")
