"""
Ejemplos de Bucles en Python
"""

# Bucle for - básico
print("=== Bucle FOR - Básico ===")
for i in range(5):
    print(f"Iteración {i}")

# Bucle for - con rango personalizado
print("\n=== Bucle FOR - Rango Personalizado ===")
for i in range(2, 10, 2):  # inicio, fin, paso
    print(f"Número: {i}")

# Bucle for - iterar sobre una lista
print("\n=== Bucle FOR - Lista de Frutas ===")
frutas = ["manzana", "banana", "naranja", "uva"]
for fruta in frutas:
    print(f"Me gusta la {fruta}")

# Bucle for - con enumerate
print("\n=== Bucle FOR - Con Índice ===")
colores = ["rojo", "verde", "azul"]
for indice, color in enumerate(colores):
    print(f"Color {indice + 1}: {color}")

# Bucle while - contador
print("\n=== Bucle WHILE - Contador ===")
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    contador += 1

# Bucle while - suma acumulativa
print("\n=== Bucle WHILE - Suma Acumulativa ===")
suma = 0
numero = 1
while numero <= 10:
    suma += numero
    numero += 1
print(f"La suma de números del 1 al 10 es: {suma}")

# Break - salir del bucle
print("\n=== Ejemplo BREAK ===")
for i in range(1, 11):
    if i == 6:
        print(f"Se encontró el número {i}, saliendo del bucle")
        break
    print(f"Número: {i}")

# Continue - saltar iteración
print("\n=== Ejemplo CONTINUE ===")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Saltar números pares
    print(f"Número impar: {i}")

# Bucles anidados - tabla de multiplicar
print("\n=== Bucles Anidados - Tabla del 2 y 3 ===")
for tabla in range(2, 4):
    print(f"\nTabla del {tabla}:")
    for numero in range(1, 6):
        resultado = tabla * numero
        print(f"  {tabla} x {numero} = {resultado}")

# Comprensión de listas
print("\n=== Comprensión de Listas ===")
cuadrados = [x**2 for x in range(1, 6)]
print(f"Cuadrados del 1 al 5: {cuadrados}")

pares = [x for x in range(1, 21) if x % 2 == 0]
print(f"Números pares del 1 al 20: {pares}")

# Ejemplo práctico: encontrar números primos
print("\n=== Números Primos del 1 al 20 ===")
for num in range(2, 21):
    es_primo = True
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            es_primo = False
            break
    if es_primo:
        print(f"{num} es primo")
