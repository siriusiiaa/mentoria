"""
Ejemplos de Diccionarios en Python
"""

# Crear diccionarios
print("=== Crear Diccionarios ===")
persona = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "Madrid",
    "profesion": "Ingeniero"
}
print(f"Persona: {persona}")

vacio = {}
print(f"Diccionario vacío: {vacio}")

# Acceder a valores
print("\n=== Acceder a Valores ===")
print(f"Nombre: {persona['nombre']}")
print(f"Edad: {persona['edad']}")
print(f"Ciudad: {persona.get('ciudad')}")
print(f"País: {persona.get('pais', 'No especificado')}")  # Valor por defecto

# Modificar y agregar
print("\n=== Modificar y Agregar ===")
print(f"Diccionario original: {persona}")

persona["edad"] = 31
print(f"Después de modificar edad: {persona}")

persona["email"] = "juan@example.com"
print(f"Después de agregar email: {persona}")

persona.update({"telefono": "123456789", "edad": 32})
print(f"Después de update: {persona}")

# Eliminar elementos
print("\n=== Eliminar Elementos ===")
del persona["telefono"]
print(f"Después de del telefono: {persona}")

email = persona.pop("email")
print(f"Después de pop email: {persona}")
print(f"Email eliminado: {email}")

# Métodos útiles
print("\n=== Métodos Útiles ===")
print(f"Claves: {list(persona.keys())}")
print(f"Valores: {list(persona.values())}")
print(f"Items (pares clave-valor): {list(persona.items())}")
print(f"Longitud: {len(persona)}")

# Iterar sobre diccionarios
print("\n=== Iterar sobre Diccionarios ===")
print("Solo claves:")
for clave in persona:
    print(f"  {clave}")

print("\nClaves y valores:")
for clave, valor in persona.items():
    print(f"  {clave}: {valor}")

# Verificar existencia de claves
print("\n=== Verificar Existencia ===")
print(f"¿'nombre' existe?: {'nombre' in persona}")
print(f"¿'telefono' existe?: {'telefono' in persona}")

# Diccionarios anidados
print("\n=== Diccionarios Anidados ===")
empresa = {
    "nombre": "TechCorp",
    "empleados": {
        "001": {"nombre": "Ana", "puesto": "CEO"},
        "002": {"nombre": "Carlos", "puesto": "CTO"},
        "003": {"nombre": "María", "puesto": "Desarrolladora"}
    },
    "fundacion": 2020
}

print(f"Nombre de la empresa: {empresa['nombre']}")
print(f"CEO: {empresa['empleados']['001']['nombre']}")
print(f"\nTodos los empleados:")
for id_empleado, datos in empresa["empleados"].items():
    print(f"  ID {id_empleado}: {datos['nombre']} - {datos['puesto']}")

# Comprensión de diccionarios
print("\n=== Comprensión de Diccionarios ===")
cuadrados = {x: x**2 for x in range(1, 6)}
print(f"Cuadrados: {cuadrados}")

palabras = ["hola", "mundo", "python"]
longitudes = {palabra: len(palabra) for palabra in palabras}
print(f"Longitudes: {longitudes}")

# Valores por defecto con setdefault
print("\n=== setdefault ===")
persona = {"nombre": "Juan", "edad": 30}
print(f"Diccionario inicial: {persona}")

ciudad = persona.setdefault("ciudad", "Madrid")
print(f"Ciudad: {ciudad}")
print(f"Después de setdefault: {persona}")

# Ejemplo práctico: contar frecuencia de palabras
print("\n=== Ejemplo Práctico: Contar Palabras ===")
texto = "python es genial python es fácil python es poderoso"
palabras = texto.split()

frecuencia = {}
for palabra in palabras:
    if palabra in frecuencia:
        frecuencia[palabra] += 1
    else:
        frecuencia[palabra] = 1

# Alternativa con get
frecuencia2 = {}
for palabra in palabras:
    frecuencia2[palabra] = frecuencia2.get(palabra, 0) + 1

print(f"Frecuencia de palabras:")
for palabra, cuenta in frecuencia.items():
    print(f"  '{palabra}': {cuenta}")

# Ejemplo: gestión de inventario
print("\n=== Ejemplo: Inventario ===")
inventario = {
    "manzanas": {"precio": 1.50, "cantidad": 100},
    "bananas": {"precio": 0.80, "cantidad": 150},
    "naranjas": {"precio": 1.20, "cantidad": 80}
}

print("Inventario:")
for producto, info in inventario.items():
    print(f"  {producto.capitalize()}: ${info['precio']} - Stock: {info['cantidad']}")

# Calcular valor total del inventario
valor_total = sum(info["precio"] * info["cantidad"] for info in inventario.values())
print(f"\nValor total del inventario: ${valor_total:.2f}")

# Ordenar diccionario por valores
print("\n=== Ordenar Diccionario ===")
puntuaciones = {"Ana": 85, "Carlos": 92, "María": 78, "Pedro": 95}
print(f"Puntuaciones originales: {puntuaciones}")

ordenado_por_valor = dict(sorted(puntuaciones.items(), key=lambda x: x[1], reverse=True))
print(f"Ordenado por puntuación: {ordenado_por_valor}")
