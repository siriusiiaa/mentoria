"""
Ejemplos de Listas en Python
"""

# Crear listas
print("=== Crear Listas ===")
numeros = [1, 2, 3, 4, 5]
frutas = ["manzana", "banana", "naranja"]
mixta = [1, "dos", 3.0, True]
vacia = []

print(f"Números: {numeros}")
print(f"Frutas: {frutas}")
print(f"Lista mixta: {mixta}")

# Acceder a elementos
print("\n=== Acceder a Elementos ===")
print(f"Primer elemento: {frutas[0]}")
print(f"Último elemento: {frutas[-1]}")
print(f"Segundo elemento: {frutas[1]}")

# Slicing (rebanado)
print("\n=== Slicing ===")
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Lista completa: {numeros}")
print(f"Primeros 5: {numeros[:5]}")
print(f"Últimos 5: {numeros[-5:]}")
print(f"Del índice 2 al 7: {numeros[2:8]}")
print(f"Cada 2 elementos: {numeros[::2]}")
print(f"Lista invertida: {numeros[::-1]}")

# Modificar listas
print("\n=== Modificar Listas ===")
colores = ["rojo", "verde", "azul"]
print(f"Lista original: {colores}")

colores[1] = "amarillo"
print(f"Después de cambiar índice 1: {colores}")

# Agregar elementos
print("\n=== Agregar Elementos ===")
frutas = ["manzana", "banana"]
print(f"Lista inicial: {frutas}")

frutas.append("naranja")
print(f"Después de append: {frutas}")

frutas.insert(0, "pera")
print(f"Después de insert en posición 0: {frutas}")

frutas.extend(["uva", "sandía"])
print(f"Después de extend: {frutas}")

# Eliminar elementos
print("\n=== Eliminar Elementos ===")
numeros = [1, 2, 3, 4, 5, 3]
print(f"Lista inicial: {numeros}")

numeros.remove(3)  # Elimina la primera ocurrencia del valor 3
print(f"Después de remove(3): {numeros}")

elemento = numeros.pop()  # Elimina y retorna el último elemento
print(f"Después de pop(): {numeros}, elemento eliminado: {elemento}")

elemento = numeros.pop(0)  # Elimina y retorna el elemento en índice 0
print(f"Después de pop(0): {numeros}, elemento eliminado: {elemento}")

del numeros[1]  # Elimina el elemento en índice 1
print(f"Después de del numeros[1]: {numeros}")

# Métodos útiles
print("\n=== Métodos Útiles ===")
numeros = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Lista original: {numeros}")
print(f"Longitud: {len(numeros)}")
print(f"Máximo: {max(numeros)}")
print(f"Mínimo: {min(numeros)}")
print(f"Suma: {sum(numeros)}")
print(f"Contar apariciones de 1: {numeros.count(1)}")
print(f"Índice del valor 5: {numeros.index(5)}")

# Ordenar listas
print("\n=== Ordenar Listas ===")
numeros = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Lista original: {numeros}")

numeros_ordenados = sorted(numeros)  # Retorna nueva lista ordenada
print(f"sorted() - nueva lista: {numeros_ordenados}")
print(f"Lista original sin cambios: {numeros}")

numeros.sort()  # Ordena la lista en su lugar
print(f"sort() - lista modificada: {numeros}")

numeros.reverse()  # Invierte la lista
print(f"reverse() - lista invertida: {numeros}")

# Verificar existencia
print("\n=== Verificar Existencia ===")
frutas = ["manzana", "banana", "naranja"]
print(f"¿'manzana' está en la lista?: {'manzana' in frutas}")
print(f"¿'pera' está en la lista?: {'pera' in frutas}")

# Comprensión de listas
print("\n=== Comprensión de Listas ===")
cuadrados = [x**2 for x in range(1, 11)]
print(f"Cuadrados del 1 al 10: {cuadrados}")

pares = [x for x in range(1, 21) if x % 2 == 0]
print(f"Números pares del 1 al 20: {pares}")

palabras = ["hola", "mundo", "python"]
mayusculas = [palabra.upper() for palabra in palabras]
print(f"En mayúsculas: {mayusculas}")

# Copiar listas
print("\n=== Copiar Listas ===")
original = [1, 2, 3]
copia_referencia = original  # Esto NO crea una copia
copia_real = original.copy()  # Esto sí crea una copia
copia_real2 = original[:]  # Otra forma de copiar

original[0] = 999
print(f"Original modificada: {original}")
print(f"Copia por referencia: {copia_referencia}")  # También cambia
print(f"Copia real: {copia_real}")  # No cambia
print(f"Copia real 2: {copia_real2}")  # No cambia

# Ejemplo práctico: filtrar y transformar
print("\n=== Ejemplo Práctico ===")
calificaciones = [85, 92, 78, 90, 88, 76, 95, 89]
print(f"Calificaciones: {calificaciones}")

aprobados = [nota for nota in calificaciones if nota >= 80]
print(f"Aprobados (>= 80): {aprobados}")

promedio = sum(calificaciones) / len(calificaciones)
print(f"Promedio: {promedio:.2f}")
