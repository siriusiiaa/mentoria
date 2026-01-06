"""
Ejemplos de Variables y Tipos de Datos en Python
"""

# Variables numéricas
edad = 25
altura = 1.75
temperatura = -5

print("=== Variables Numéricas ===")
print(f"Edad: {edad} años")
print(f"Altura: {altura} metros")
print(f"Temperatura: {temperatura}°C")

# Variables de texto
nombre = "María"
apellido = "García"
nombre_completo = nombre + " " + apellido

print("\n=== Variables de Texto ===")
print(f"Nombre completo: {nombre_completo}")

# Variables booleanas
es_estudiante = True
tiene_trabajo = False

print("\n=== Variables Booleanas ===")
print(f"¿Es estudiante?: {es_estudiante}")
print(f"¿Tiene trabajo?: {tiene_trabajo}")

# Conversión de tipos
numero_texto = "123"
numero_entero = int(numero_texto)
numero_decimal = float(numero_texto)

print("\n=== Conversión de Tipos ===")
print(f"Texto: '{numero_texto}' (tipo: {type(numero_texto).__name__})")
print(f"Entero: {numero_entero} (tipo: {type(numero_entero).__name__})")
print(f"Decimal: {numero_decimal} (tipo: {type(numero_decimal).__name__})")

# Múltiples asignaciones
x, y, z = 10, 20, 30
print("\n=== Múltiples Asignaciones ===")
print(f"x={x}, y={y}, z={z}")

# Intercambiar valores
a = 5
b = 10
print(f"\nAntes: a={a}, b={b}")
a, b = b, a
print(f"Después: a={a}, b={b}")
