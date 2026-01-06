# Ejemplos de Python

Esta carpeta contiene ejemplos prácticos que complementan el tutorial básico de Python.

## Archivos de Ejemplo

### 01_variables.py
Ejemplos de variables y tipos de datos:
- Variables numéricas (int, float)
- Cadenas de texto (strings)
- Booleanos
- Conversión de tipos
- Múltiples asignaciones

### 02_operadores.py
Ejemplos de operadores:
- Operadores aritméticos (+, -, *, /, //, %, **)
- Operadores de comparación (==, !=, <, >, <=, >=)
- Operadores lógicos (and, or, not)
- Operadores de asignación (=, +=, -=, etc.)

### 03_estructuras_control.py
Ejemplos de estructuras de control:
- if, elif, else
- Operador ternario
- Múltiples condiciones
- Ejemplos prácticos (mayoría de edad, calificaciones, año bisiesto)

### 04_bucles.py
Ejemplos de bucles:
- Bucle for con range
- Bucle for con listas
- Bucle while
- break y continue
- Bucles anidados
- Comprensión de listas

### 05_listas.py
Ejemplos de listas:
- Crear y acceder a listas
- Slicing (rebanado)
- Modificar listas
- Métodos de listas (append, insert, remove, pop, etc.)
- Ordenar listas
- Comprensión de listas

### 06_diccionarios.py
Ejemplos de diccionarios:
- Crear y acceder a diccionarios
- Modificar y agregar elementos
- Métodos de diccionarios
- Diccionarios anidados
- Comprensión de diccionarios
- Ejemplos prácticos (inventario, frecuencia de palabras)

### 07_funciones.py
Ejemplos de funciones:
- Funciones simples
- Parámetros y valores de retorno
- Parámetros por defecto
- Múltiples valores de retorno
- *args y **kwargs
- Funciones lambda
- Funciones recursivas

### 08_ejercicios_practicos.py
Ejercicios prácticos completos:
1. Calculadora simple
2. Verificar números primos
3. Palíndromos
4. Secuencia Fibonacci
5. Contar vocales y consonantes
6. Juego de adivinar el número
7. Ordenar lista de estudiantes
8. Frecuencia de palabras
9. Validar contraseñas
10. Conversor de temperatura

## Cómo usar estos ejemplos

### Ejecutar un archivo individual
```bash
python3 ejemplos/01_variables.py
```

### Ejecutar todos los ejemplos
```bash
# Desde el directorio ejemplos
for archivo in *.py; do
    echo "=== Ejecutando $archivo ==="
    python3 "$archivo"
    echo
done
```

### Modificar y experimentar
Estos archivos están diseñados para que los modifiques y experimentes:
- Cambia los valores de las variables
- Añade nuevos ejemplos
- Prueba diferentes casos
- Crea tus propias versiones

## Requisitos

- Python 3.6 o superior
- No se requieren bibliotecas externas

## Consejos para aprender

1. **Lee el código**: Antes de ejecutar, lee y trata de entender qué hace cada línea
2. **Ejecuta**: Corre el archivo y observa la salida
3. **Modifica**: Cambia valores y parámetros para ver qué pasa
4. **Experimenta**: Crea tus propias variaciones
5. **Practica**: La repetición es clave para el aprendizaje

## Recursos adicionales

- [Tutorial completo](../tutorial_python_basico.md) - Tutorial principal con explicaciones detalladas
- [Documentación oficial de Python](https://docs.python.org/es/)
- [Python.org](https://www.python.org/)
