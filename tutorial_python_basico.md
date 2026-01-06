# Tutorial Básico de Python

## Índice
1. [Introducción](#introducción)
2. [Instalación y Configuración](#instalación-y-configuración)
3. [Variables y Tipos de Datos](#variables-y-tipos-de-datos)
4. [Operadores](#operadores)
5. [Estructuras de Control](#estructuras-de-control)
6. [Bucles](#bucles)
7. [Listas y Tuplas](#listas-y-tuplas)
8. [Diccionarios](#diccionarios)
9. [Funciones](#funciones)
10. [Manejo de Errores](#manejo-de-errores)
11. [Ejercicios Prácticos](#ejercicios-prácticos)

---

## Introducción

Python es un lenguaje de programación de alto nivel, interpretado y de propósito general. Es conocido por su sintaxis clara y legible, lo que lo hace ideal para principiantes.

### Características principales:
- **Fácil de aprender**: Sintaxis simple y clara
- **Versátil**: Desarrollo web, ciencia de datos, IA, automatización, etc.
- **Gran comunidad**: Abundante documentación y bibliotecas
- **Multiplataforma**: Funciona en Windows, macOS y Linux

---

## Instalación y Configuración

### Verificar si Python está instalado
```bash
python --version
# o
python3 --version
```

### Ejecutar Python
```bash
# Modo interactivo
python3

# Ejecutar un script
python3 mi_script.py
```

---

## Variables y Tipos de Datos

### Variables
En Python, no necesitas declarar el tipo de variable. El tipo se asigna automáticamente.

```python
# Números enteros
edad = 25
año = 2024

# Números decimales (float)
precio = 19.99
temperatura = -5.3

# Cadenas de texto (strings)
nombre = "María"
apellido = 'García'
mensaje = """Este es un
mensaje de varias líneas"""

# Booleanos
es_mayor_de_edad = True
esta_activo = False

# Imprimir variables
print("Hola, mi nombre es", nombre)
print(f"Tengo {edad} años")  # f-string (recomendado)
```

### Tipos de datos básicos
```python
# Verificar el tipo de una variable
print(type(edad))        # <class 'int'>
print(type(precio))      # <class 'float'>
print(type(nombre))      # <class 'str'>
print(type(es_mayor_de_edad))  # <class 'bool'>

# Conversión de tipos
numero_texto = "123"
numero_entero = int(numero_texto)
numero_float = float(numero_texto)
texto = str(456)
```

---

## Operadores

### Operadores Aritméticos
```python
a = 10
b = 3

suma = a + b           # 13
resta = a - b          # 7
multiplicacion = a * b # 30
division = a / b       # 3.333...
division_entera = a // b  # 3
modulo = a % b         # 1 (resto de la división)
potencia = a ** b      # 1000
```

### Operadores de Comparación
```python
x = 5
y = 10

print(x == y)  # False (igual a)
print(x != y)  # True (diferente de)
print(x < y)   # True (menor que)
print(x > y)   # False (mayor que)
print(x <= y)  # True (menor o igual)
print(x >= y)  # False (mayor o igual)
```

### Operadores Lógicos
```python
edad = 20
tiene_licencia = True

# AND - ambas condiciones deben ser verdaderas
puede_conducir = edad >= 18 and tiene_licencia

# OR - al menos una condición debe ser verdadera
es_estudiante = edad < 25 or tiene_licencia

# NOT - invierte el valor booleano
no_tiene_licencia = not tiene_licencia
```

---

## Estructuras de Control

### if, elif, else
```python
edad = 18

if edad < 18:
    print("Eres menor de edad")
elif edad == 18:
    print("Acabas de cumplir la mayoría de edad")
else:
    print("Eres mayor de edad")

# Operador ternario (if en una línea)
mensaje = "Mayor" if edad >= 18 else "Menor"
```

### Ejemplos prácticos
```python
# Verificar si un número es par o impar
numero = 7

if numero % 2 == 0:
    print(f"{numero} es par")
else:
    print(f"{numero} es impar")

# Múltiples condiciones
nota = 85

if nota >= 90:
    calificacion = "A"
elif nota >= 80:
    calificacion = "B"
elif nota >= 70:
    calificacion = "C"
elif nota >= 60:
    calificacion = "D"
else:
    calificacion = "F"

print(f"Tu calificación es: {calificacion}")
```

---

## Bucles

### Bucle for
```python
# Iterar sobre un rango
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Rango con inicio y fin
for i in range(2, 8):
    print(i)  # 2, 3, 4, 5, 6, 7

# Rango con paso
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Iterar sobre una lista
frutas = ["manzana", "banana", "naranja"]
for fruta in frutas:
    print(fruta)

# Iterar con índice
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")
```

### Bucle while
```python
# Contador simple
contador = 0
while contador < 5:
    print(contador)
    contador += 1

# Con condición
numero = 1
while numero <= 10:
    if numero % 2 == 0:
        print(f"{numero} es par")
    numero += 1
```

### Control de bucles
```python
# break - termina el bucle
for i in range(10):
    if i == 5:
        break
    print(i)  # 0, 1, 2, 3, 4

# continue - salta a la siguiente iteración
for i in range(5):
    if i == 2:
        continue
    print(i)  # 0, 1, 3, 4
```

---

## Listas y Tuplas

### Listas
Las listas son colecciones ordenadas y mutables.

```python
# Crear una lista
numeros = [1, 2, 3, 4, 5]
mixta = [1, "dos", 3.0, True]
vacia = []

# Acceder a elementos (índice comienza en 0)
print(numeros[0])   # 1
print(numeros[-1])  # 5 (último elemento)
print(numeros[1:4]) # [2, 3, 4] (slicing)

# Modificar elementos
numeros[0] = 10
print(numeros)  # [10, 2, 3, 4, 5]

# Métodos de listas
frutas = ["manzana", "banana"]
frutas.append("naranja")      # Agregar al final
frutas.insert(0, "pera")      # Insertar en posición
frutas.remove("banana")       # Eliminar por valor
elemento = frutas.pop()       # Eliminar y retornar último
frutas.sort()                 # Ordenar
frutas.reverse()              # Invertir
longitud = len(frutas)        # Obtener longitud

# Verificar si existe un elemento
if "manzana" in frutas:
    print("Hay manzanas")

# Comprensión de listas
cuadrados = [x**2 for x in range(10)]
pares = [x for x in range(20) if x % 2 == 0]
```

### Tuplas
Las tuplas son colecciones ordenadas e inmutables.

```python
# Crear una tupla
coordenadas = (10, 20)
mi_tupla = (1, "dos", 3.0)
tupla_un_elemento = (1,)  # Nota la coma

# Acceder a elementos
print(coordenadas[0])  # 10

# Las tuplas no se pueden modificar
# coordenadas[0] = 5  # Esto daría error

# Desempaquetado
x, y = coordenadas
print(f"x={x}, y={y}")
```

---

## Diccionarios

Los diccionarios almacenan pares clave-valor.

```python
# Crear un diccionario
persona = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "Madrid"
}

# Acceder a valores
print(persona["nombre"])      # Juan
print(persona.get("edad"))    # 30
print(persona.get("pais", "No especificado"))  # Valor por defecto

# Modificar y agregar
persona["edad"] = 31
persona["profesion"] = "Ingeniero"

# Eliminar
del persona["ciudad"]
profesion = persona.pop("profesion")

# Métodos útiles
claves = persona.keys()       # Obtener todas las claves
valores = persona.values()    # Obtener todos los valores
items = persona.items()       # Obtener pares clave-valor

# Iterar sobre un diccionario
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

# Verificar si existe una clave
if "nombre" in persona:
    print("El nombre existe")

# Diccionario por comprensión
cuadrados_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

---

## Funciones

### Definir funciones
```python
# Función simple
def saludar():
    print("¡Hola!")

saludar()  # Llamar a la función

# Función con parámetros
def saludar_persona(nombre):
    print(f"¡Hola, {nombre}!")

saludar_persona("María")

# Función con valor de retorno
def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print(resultado)  # 8

# Parámetros con valores por defecto
def saludar_idioma(nombre, idioma="español"):
    if idioma == "español":
        return f"¡Hola, {nombre}!"
    elif idioma == "inglés":
        return f"Hello, {nombre}!"
    else:
        return f"Hi, {nombre}!"

print(saludar_idioma("Ana"))              # ¡Hola, Ana!
print(saludar_idioma("John", "inglés"))   # Hello, John!

# Múltiples valores de retorno
def operaciones(a, b):
    suma = a + b
    resta = a - b
    multiplicacion = a * b
    return suma, resta, multiplicacion

s, r, m = operaciones(10, 5)
print(f"Suma: {s}, Resta: {r}, Multiplicación: {m}")

# Argumentos variables
def sumar_varios(*numeros):
    total = 0
    for num in numeros:
        total += num
    return total

print(sumar_varios(1, 2, 3, 4, 5))  # 15

# Argumentos con nombre (kwargs)
def crear_perfil(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

crear_perfil(nombre="Pedro", edad=25, ciudad="Barcelona")
```

### Funciones lambda
```python
# Función lambda (anónima)
cuadrado = lambda x: x**2
print(cuadrado(5))  # 25

sumar = lambda a, b: a + b
print(sumar(3, 7))  # 10

# Uso con map, filter, sorted
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x**2, numeros))
pares = list(filter(lambda x: x % 2 == 0, numeros))
```

---

## Manejo de Errores

### try, except, finally
```python
# Manejo básico de errores
try:
    numero = int(input("Ingresa un número: "))
    resultado = 10 / numero
    print(f"Resultado: {resultado}")
except ValueError:
    print("Error: Debes ingresar un número válido")
except ZeroDivisionError:
    print("Error: No se puede dividir por cero")
except Exception as e:
    print(f"Error inesperado: {e}")
else:
    print("La operación se completó exitosamente")
finally:
    print("Este bloque siempre se ejecuta")

# Lanzar excepciones
def dividir(a, b):
    if b == 0:
        raise ValueError("El divisor no puede ser cero")
    return a / b

try:
    resultado = dividir(10, 0)
except ValueError as e:
    print(f"Error: {e}")
```

---

## Ejercicios Prácticos

### Ejercicio 1: Calculadora Simple
```python
def calculadora():
    print("=== Calculadora Simple ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = int(input("Elige una opción: "))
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

# calculadora()  # Descomenta para ejecutar
```

### Ejercicio 2: Verificar Número Primo
```python
def es_primo(numero):
    if numero < 2:
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True

# Probar la función
for num in range(1, 21):
    if es_primo(num):
        print(f"{num} es primo")
```

### Ejercicio 3: Invertir una Cadena
```python
def invertir_cadena(texto):
    return texto[::-1]

# Método alternativo
def invertir_cadena_v2(texto):
    invertida = ""
    for char in texto:
        invertida = char + invertida
    return invertida

texto = "Python"
print(invertir_cadena(texto))     # nohtyP
print(invertir_cadena_v2(texto))  # nohtyP
```

### Ejercicio 4: Contar Palabras
```python
def contar_palabras(texto):
    palabras = texto.split()
    frecuencia = {}

    for palabra in palabras:
        palabra = palabra.lower().strip(".,!?")
        if palabra in frecuencia:
            frecuencia[palabra] += 1
        else:
            frecuencia[palabra] = 1

    return frecuencia

texto = "Python es genial. Python es fácil de aprender."
resultado = contar_palabras(texto)
print(resultado)
```

### Ejercicio 5: Fibonacci
```python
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

print(fibonacci(10))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

### Ejercicio 6: Lista de Tareas
```python
class ListaTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append({"tarea": tarea, "completada": False})
        print(f"Tarea '{tarea}' agregada")

    def completar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice]["completada"] = True
            print(f"Tarea '{self.tareas[indice]['tarea']}' completada")
        else:
            print("Índice no válido")

    def mostrar_tareas(self):
        if not self.tareas:
            print("No hay tareas")
            return

        for i, tarea in enumerate(self.tareas):
            estado = "✓" if tarea["completada"] else "✗"
            print(f"{i}. [{estado}] {tarea['tarea']}")

# Usar la lista de tareas
# mi_lista = ListaTareas()
# mi_lista.agregar_tarea("Aprender Python")
# mi_lista.agregar_tarea("Hacer ejercicios")
# mi_lista.mostrar_tareas()
# mi_lista.completar_tarea(0)
# mi_lista.mostrar_tareas()
```

---

## Recursos Adicionales

### Documentación Oficial
- [Python.org](https://www.python.org/)
- [Documentación de Python en español](https://docs.python.org/es/)

### Práctica
- [HackerRank](https://www.hackerrank.com/domains/python)
- [LeetCode](https://leetcode.com/)
- [Codewars](https://www.codewars.com/)

### Tutoriales Interactivos
- [Codecademy](https://www.codecademy.com/learn/learn-python-3)
- [Real Python](https://realpython.com/)
- [W3Schools](https://www.w3schools.com/python/)

---

## Próximos Pasos

Una vez domines estos conceptos básicos, puedes avanzar a:

1. **Programación Orientada a Objetos (POO)**
   - Clases y objetos
   - Herencia
   - Polimorfismo
   - Encapsulación

2. **Manejo de Archivos**
   - Lectura y escritura de archivos
   - Trabajo con CSV, JSON, XML

3. **Módulos y Paquetes**
   - Importar módulos
   - Crear tus propios módulos
   - Pip y bibliotecas externas

4. **Bibliotecas Populares**
   - NumPy (computación numérica)
   - Pandas (análisis de datos)
   - Matplotlib (visualización)
   - Flask/Django (desarrollo web)
   - Requests (peticiones HTTP)

---

## Conclusión

Este tutorial cubre los fundamentos de Python. La mejor manera de aprender es practicando. Intenta resolver los ejercicios y crear tus propios proyectos pequeños.

**Recuerda:**
- La práctica constante es clave
- Lee el código de otros programadores
- Participa en la comunidad
- No tengas miedo de cometer errores

¡Feliz codificación! 🐍
