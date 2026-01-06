"""
Ejemplos de Estructuras de Control en Python
"""

# Ejemplo 1: Verificar si es mayor de edad
print("=== Ejemplo 1: Mayoría de Edad ===")
edad = 18

if edad < 18:
    print(f"Con {edad} años, eres menor de edad")
elif edad == 18:
    print(f"Con {edad} años, acabas de alcanzar la mayoría de edad")
else:
    print(f"Con {edad} años, eres mayor de edad")

# Ejemplo 2: Calificaciones
print("\n=== Ejemplo 2: Sistema de Calificaciones ===")
nota = 85

if nota >= 90:
    calificacion = "A - Excelente"
elif nota >= 80:
    calificacion = "B - Muy bien"
elif nota >= 70:
    calificacion = "C - Bien"
elif nota >= 60:
    calificacion = "D - Suficiente"
else:
    calificacion = "F - Reprobado"

print(f"Nota: {nota}")
print(f"Calificación: {calificacion}")

# Ejemplo 3: Par o Impar
print("\n=== Ejemplo 3: Par o Impar ===")
numero = 7

if numero % 2 == 0:
    print(f"{numero} es un número par")
else:
    print(f"{numero} es un número impar")

# Ejemplo 4: Número positivo, negativo o cero
print("\n=== Ejemplo 4: Signo del Número ===")
valor = -5

if valor > 0:
    print(f"{valor} es positivo")
elif valor < 0:
    print(f"{valor} es negativo")
else:
    print(f"{valor} es cero")

# Ejemplo 5: Operador ternario
print("\n=== Ejemplo 5: Operador Ternario ===")
edad = 20
puede_votar = "Sí" if edad >= 18 else "No"
print(f"¿Puede votar? {puede_votar}")

# Ejemplo 6: Múltiples condiciones
print("\n=== Ejemplo 6: Categoría de Edad ===")
edad = 35

if edad < 13:
    categoria = "Niño"
elif 13 <= edad < 18:
    categoria = "Adolescente"
elif 18 <= edad < 60:
    categoria = "Adulto"
else:
    categoria = "Adulto Mayor"

print(f"Con {edad} años, eres: {categoria}")

# Ejemplo 7: Verificar año bisiesto
print("\n=== Ejemplo 7: Año Bisiesto ===")
año = 2024

if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
    print(f"{año} es un año bisiesto")
else:
    print(f"{año} no es un año bisiesto")
