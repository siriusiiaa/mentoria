"""
Ejemplos de Funciones en Python
"""

# Función simple sin parámetros
def saludar():
    print("¡Hola, mundo!")

print("=== Función Simple ===")
saludar()

# Función con parámetros
def saludar_persona(nombre):
    print(f"¡Hola, {nombre}!")

print("\n=== Función con Parámetros ===")
saludar_persona("María")
saludar_persona("Carlos")

# Función con retorno
def sumar(a, b):
    return a + b

print("\n=== Función con Retorno ===")
resultado = sumar(5, 3)
print(f"5 + 3 = {resultado}")
print(f"10 + 20 = {sumar(10, 20)}")

# Función con parámetros por defecto
def presentarse(nombre, edad=18, ciudad="Madrid"):
    return f"Me llamo {nombre}, tengo {edad} años y vivo en {ciudad}"

print("\n=== Parámetros por Defecto ===")
print(presentarse("Ana"))
print(presentarse("Carlos", 25))
print(presentarse("María", 30, "Barcelona"))

# Múltiples valores de retorno
def operaciones_basicas(a, b):
    suma = a + b
    resta = a - b
    multiplicacion = a * b
    division = a / b if b != 0 else None
    return suma, resta, multiplicacion, division

print("\n=== Múltiples Valores de Retorno ===")
s, r, m, d = operaciones_basicas(10, 5)
print(f"Suma: {s}, Resta: {r}, Multiplicación: {m}, División: {d}")

# Argumentos variables (*args)
def sumar_varios(*numeros):
    total = 0
    for num in numeros:
        total += num
    return total

print("\n=== Argumentos Variables (*args) ===")
print(f"Suma de 1, 2, 3: {sumar_varios(1, 2, 3)}")
print(f"Suma de 1, 2, 3, 4, 5: {sumar_varios(1, 2, 3, 4, 5)}")
print(f"Suma de 10, 20: {sumar_varios(10, 20)}")

# Argumentos con nombre (**kwargs)
def crear_perfil(**datos):
    print("Perfil creado:")
    for clave, valor in datos.items():
        print(f"  {clave}: {valor}")

print("\n=== Argumentos con Nombre (**kwargs) ===")
crear_perfil(nombre="Pedro", edad=25, ciudad="Barcelona", profesion="Desarrollador")

# Función con documentación
def calcular_area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.

    Args:
        base (float): La base del rectángulo
        altura (float): La altura del rectángulo

    Returns:
        float: El área del rectángulo
    """
    return base * altura

print("\n=== Función con Documentación ===")
print(f"Área de rectángulo (5x3): {calcular_area_rectangulo(5, 3)}")
print(f"Documentación: {calcular_area_rectangulo.__doc__}")

# Funciones lambda
print("\n=== Funciones Lambda ===")
cuadrado = lambda x: x**2
print(f"Cuadrado de 5: {cuadrado(5)}")

sumar_lambda = lambda a, b: a + b
print(f"Suma de 3 y 7: {sumar_lambda(3, 7)}")

# Lambda con map, filter, sorted
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x**2, numeros))
print(f"Cuadrados: {cuadrados}")

pares = list(filter(lambda x: x % 2 == 0, numeros))
print(f"Números pares: {pares}")

palabras = ["python", "es", "genial"]
ordenadas = sorted(palabras, key=lambda x: len(x))
print(f"Ordenadas por longitud: {ordenadas}")

# Función recursiva
def factorial(n):
    """Calcula el factorial de n de forma recursiva"""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("\n=== Función Recursiva ===")
print(f"Factorial de 5: {factorial(5)}")
print(f"Factorial de 7: {factorial(7)}")

# Función que retorna otra función
def crear_multiplicador(factor):
    def multiplicar(numero):
        return numero * factor
    return multiplicar

print("\n=== Función que Retorna Función ===")
multiplicar_por_2 = crear_multiplicador(2)
multiplicar_por_5 = crear_multiplicador(5)

print(f"5 x 2 = {multiplicar_por_2(5)}")
print(f"5 x 5 = {multiplicar_por_5(5)}")

# Ejemplos prácticos
def es_primo(numero):
    """Verifica si un número es primo"""
    if numero < 2:
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True

def fibonacci(n):
    """Genera los primeros n números de Fibonacci"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib

def invertir_cadena(texto):
    """Invierte una cadena de texto"""
    return texto[::-1]

print("\n=== Ejemplos Prácticos ===")
print(f"¿7 es primo?: {es_primo(7)}")
print(f"¿10 es primo?: {es_primo(10)}")
print(f"Fibonacci(10): {fibonacci(10)}")
print(f"Invertir 'Python': {invertir_cadena('Python')}")

# Función con manejo de errores
def dividir_seguro(a, b):
    """Divide dos números con manejo de errores"""
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: No se puede dividir por cero"
    except TypeError:
        return "Error: Los argumentos deben ser números"

print("\n=== Función con Manejo de Errores ===")
print(f"10 / 2 = {dividir_seguro(10, 2)}")
print(f"10 / 0 = {dividir_seguro(10, 0)}")
print(f"10 / 'a' = {dividir_seguro(10, 'a')}")
