"""
Ejemplos de Operadores en Python
"""

# Operadores aritméticos
a = 15
b = 4

print("=== Operadores Aritméticos ===")
print(f"a = {a}, b = {b}")
print(f"Suma: {a} + {b} = {a + b}")
print(f"Resta: {a} - {b} = {a - b}")
print(f"Multiplicación: {a} * {b} = {a * b}")
print(f"División: {a} / {b} = {a / b}")
print(f"División entera: {a} // {b} = {a // b}")
print(f"Módulo: {a} % {b} = {a % b}")
print(f"Potencia: {a} ** {b} = {a ** b}")

# Operadores de comparación
x = 10
y = 20

print("\n=== Operadores de Comparación ===")
print(f"x = {x}, y = {y}")
print(f"{x} == {y}: {x == y}")
print(f"{x} != {y}: {x != y}")
print(f"{x} < {y}: {x < y}")
print(f"{x} > {y}: {x > y}")
print(f"{x} <= {y}: {x <= y}")
print(f"{x} >= {y}: {x >= y}")

# Operadores lógicos
edad = 25
tiene_licencia = True
es_fin_de_semana = False

print("\n=== Operadores Lógicos ===")
print(f"Edad: {edad}, Tiene licencia: {tiene_licencia}")
print(f"Puede conducir (edad >= 18 AND tiene_licencia): {edad >= 18 and tiene_licencia}")
print(f"Puede salir (es fin de semana OR no tiene trabajo): {es_fin_de_semana or not tiene_licencia}")
print(f"NOT tiene_licencia: {not tiene_licencia}")

# Operadores de asignación
numero = 10
print("\n=== Operadores de Asignación ===")
print(f"Valor inicial: {numero}")

numero += 5  # numero = numero + 5
print(f"Después de += 5: {numero}")

numero -= 3  # numero = numero - 3
print(f"Después de -= 3: {numero}")

numero *= 2  # numero = numero * 2
print(f"Después de *= 2: {numero}")

numero //= 4  # numero = numero // 4
print(f"Después de //= 4: {numero}")
