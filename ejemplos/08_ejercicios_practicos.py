"""
Ejercicios Prácticos de Python
"""

# Ejercicio 1: Calculadora Simple
def calculadora():
    """Calculadora simple con las 4 operaciones básicas"""
    print("=== CALCULADORA SIMPLE ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    try:
        opcion = int(input("Elige una opción (1-4): "))
        num1 = float(input("Primer número: "))
        num2 = float(input("Segundo número: "))

        if opcion == 1:
            print(f"Resultado: {num1 + num2}")
        elif opcion == 2:
            print(f"Resultado: {num1 - num2}")
        elif opcion == 3:
            print(f"Resultado: {num1 * num2}")
        elif opcion == 4:
            if num2 != 0:
                print(f"Resultado: {num1 / num2}")
            else:
                print("Error: No se puede dividir por cero")
        else:
            print("Opción no válida")
    except ValueError:
        print("Error: Debes ingresar números válidos")

# Ejercicio 2: Verificar número primo
def es_primo(numero):
    """Verifica si un número es primo"""
    if numero < 2:
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True

def mostrar_primos(limite):
    """Muestra todos los números primos hasta el límite"""
    print(f"\n=== NÚMEROS PRIMOS HASTA {limite} ===")
    primos = [num for num in range(2, limite + 1) if es_primo(num)]
    print(f"Números primos: {primos}")
    print(f"Total: {len(primos)} números primos")

# Ejercicio 3: Palíndromo
def es_palindromo(texto):
    """Verifica si un texto es palíndromo (se lee igual al derecho y al revés)"""
    # Limpiar el texto: eliminar espacios y convertir a minúsculas
    texto_limpio = texto.replace(" ", "").lower()
    return texto_limpio == texto_limpio[::-1]

def probar_palindromos():
    """Prueba varios palíndromos"""
    print("\n=== VERIFICAR PALÍNDROMOS ===")
    palabras = ["ana", "radar", "python", "reconocer", "anita lava la tina"]

    for palabra in palabras:
        resultado = "SÍ" if es_palindromo(palabra) else "NO"
        print(f"'{palabra}' es palíndromo: {resultado}")

# Ejercicio 4: Fibonacci
def fibonacci(n):
    """Genera los primeros n números de la secuencia Fibonacci"""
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

def mostrar_fibonacci():
    """Muestra la secuencia Fibonacci"""
    print("\n=== SECUENCIA FIBONACCI ===")
    for i in [5, 10, 15]:
        print(f"Primeros {i} números: {fibonacci(i)}")

# Ejercicio 5: Contar vocales y consonantes
def contar_letras(texto):
    """Cuenta vocales y consonantes en un texto"""
    vocales = "aeiouáéíóú"
    texto_limpio = texto.lower()

    num_vocales = sum(1 for char in texto_limpio if char in vocales)
    num_consonantes = sum(1 for char in texto_limpio if char.isalpha() and char not in vocales)

    return num_vocales, num_consonantes

def analizar_texto():
    """Analiza un texto"""
    print("\n=== ANÁLISIS DE TEXTO ===")
    textos = ["Python es genial", "Hola mundo", "Programación"]

    for texto in textos:
        vocales, consonantes = contar_letras(texto)
        print(f"'{texto}':")
        print(f"  Vocales: {vocales}, Consonantes: {consonantes}")

# Ejercicio 6: Adivinar número
def juego_adivinar():
    """Juego de adivinar un número"""
    import random

    print("\n=== JUEGO: ADIVINA EL NÚMERO ===")
    numero_secreto = random.randint(1, 100)
    intentos = 0
    max_intentos = 10

    print(f"Adivina el número entre 1 y 100. Tienes {max_intentos} intentos.")

    while intentos < max_intentos:
        try:
            intento = int(input(f"\nIntento {intentos + 1}/{max_intentos}: "))
            intentos += 1

            if intento < numero_secreto:
                print("Muy bajo. Intenta con un número mayor.")
            elif intento > numero_secreto:
                print("Muy alto. Intenta con un número menor.")
            else:
                print(f"¡Felicitaciones! Adivinaste el número en {intentos} intentos.")
                return
        except ValueError:
            print("Por favor, ingresa un número válido.")

    print(f"\nGame Over. El número era {numero_secreto}")

# Ejercicio 7: Ordenar lista de diccionarios
def ordenar_estudiantes():
    """Ordena una lista de estudiantes por calificación"""
    print("\n=== ORDENAR ESTUDIANTES ===")

    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 85},
        {"nombre": "Carlos", "edad": 22, "calificacion": 92},
        {"nombre": "María", "edad": 21, "calificacion": 78},
        {"nombre": "Pedro", "edad": 23, "calificacion": 95},
        {"nombre": "Laura", "edad": 20, "calificacion": 88}
    ]

    print("Lista original:")
    for est in estudiantes:
        print(f"  {est['nombre']}: {est['calificacion']}")

    # Ordenar por calificación (mayor a menor)
    ordenados = sorted(estudiantes, key=lambda x: x['calificacion'], reverse=True)

    print("\nOrdenados por calificación:")
    for i, est in enumerate(ordenados, 1):
        print(f"  {i}. {est['nombre']}: {est['calificacion']}")

# Ejercicio 8: Frecuencia de palabras
def frecuencia_palabras(texto):
    """Cuenta la frecuencia de cada palabra en un texto"""
    palabras = texto.lower().split()
    frecuencia = {}

    for palabra in palabras:
        # Limpiar signos de puntuación
        palabra_limpia = palabra.strip(".,!?;:")
        frecuencia[palabra_limpia] = frecuencia.get(palabra_limpia, 0) + 1

    return frecuencia

def analizar_frecuencia():
    """Analiza la frecuencia de palabras"""
    print("\n=== FRECUENCIA DE PALABRAS ===")
    texto = "Python es genial. Python es fácil de aprender. Python es poderoso."

    print(f"Texto: {texto}\n")
    freq = frecuencia_palabras(texto)

    print("Frecuencia de palabras:")
    for palabra, cuenta in sorted(freq.items(), key=lambda x: x[1], reverse=True):
        print(f"  '{palabra}': {cuenta}")

# Ejercicio 9: Validar contraseña
def validar_contrasena(contrasena):
    """
    Valida que una contraseña cumpla con los requisitos:
    - Al menos 8 caracteres
    - Al menos una letra mayúscula
    - Al menos una letra minúscula
    - Al menos un número
    """
    if len(contrasena) < 8:
        return False, "Debe tener al menos 8 caracteres"

    tiene_mayuscula = any(c.isupper() for c in contrasena)
    tiene_minuscula = any(c.islower() for c in contrasena)
    tiene_numero = any(c.isdigit() for c in contrasena)

    if not tiene_mayuscula:
        return False, "Debe tener al menos una letra mayúscula"
    if not tiene_minuscula:
        return False, "Debe tener al menos una letra minúscula"
    if not tiene_numero:
        return False, "Debe tener al menos un número"

    return True, "Contraseña válida"

def probar_contrasenas():
    """Prueba varias contraseñas"""
    print("\n=== VALIDACIÓN DE CONTRASEÑAS ===")
    contrasenas = ["abc123", "Password1", "password", "PASS123", "P@ssw0rd"]

    for pwd in contrasenas:
        es_valida, mensaje = validar_contrasena(pwd)
        estado = "✓" if es_valida else "✗"
        print(f"{estado} '{pwd}': {mensaje}")

# Ejercicio 10: Convertir temperatura
def celsius_a_fahrenheit(celsius):
    """Convierte de Celsius a Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_a_celsius(fahrenheit):
    """Convierte de Fahrenheit a Celsius"""
    return (fahrenheit - 32) * 5/9

def conversor_temperatura():
    """Conversor de temperatura"""
    print("\n=== CONVERSOR DE TEMPERATURA ===")
    temperaturas_c = [0, 20, 37, 100]

    for temp_c in temperaturas_c:
        temp_f = celsius_a_fahrenheit(temp_c)
        print(f"{temp_c}°C = {temp_f:.1f}°F")

    print()
    temperaturas_f = [32, 68, 98.6, 212]

    for temp_f in temperaturas_f:
        temp_c = fahrenheit_a_celsius(temp_f)
        print(f"{temp_f}°F = {temp_c:.1f}°C")

# Ejecutar todos los ejemplos
if __name__ == "__main__":
    print("EJERCICIOS PRÁCTICOS DE PYTHON")
    print("=" * 50)

    # Descomentar para ejecutar cada ejercicio:

    # Ejercicio 1
    # calculadora()

    # Ejercicio 2
    mostrar_primos(30)

    # Ejercicio 3
    probar_palindromos()

    # Ejercicio 4
    mostrar_fibonacci()

    # Ejercicio 5
    analizar_texto()

    # Ejercicio 6
    # juego_adivinar()  # Comentado porque es interactivo

    # Ejercicio 7
    ordenar_estudiantes()

    # Ejercicio 8
    analizar_frecuencia()

    # Ejercicio 9
    probar_contrasenas()

    # Ejercicio 10
    conversor_temperatura()

    print("\n" + "=" * 50)
    print("Para ejecutar el juego de adivinar o la calculadora,")
    print("descomenta las líneas correspondientes en el código.")
