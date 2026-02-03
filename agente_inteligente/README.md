# 🤖 Framework de Agentes Inteligentes

Un framework educativo completo para aprender a crear agentes inteligentes desde cero, con ejemplos prácticos y documentación detallada.

## 📚 Tabla de Contenidos

1. [¿Qué es un Agente Inteligente?](#qué-es-un-agente-inteligente)
2. [Instalación y Uso](#instalación-y-uso)
3. [Arquitectura del Framework](#arquitectura-del-framework)
4. [Tipos de Agentes](#tipos-de-agentes)
5. [Ejemplos Prácticos](#ejemplos-prácticos)
6. [Tutorial Paso a Paso](#tutorial-paso-a-paso)
7. [Referencia de la API](#referencia-de-la-api)

## 🎯 ¿Qué es un Agente Inteligente?

Un **agente inteligente** es cualquier entidad que:

- 👁️ **PERCIBE** su entorno mediante sensores
- 🤖 **ACTÚA** sobre el entorno mediante actuadores
- 🎯 **TIENE UN OBJETIVO** que desea alcanzar
- 🧠 **TOMA DECISIONES** autónomas

### Ejemplos Cotidianos

- **Termostato**: Percibe temperatura, actúa encendiendo/apagando calefacción
- **Robot Aspiradora**: Percibe obstáculos, actúa moviéndose y limpiando
- **GPS**: Percibe ubicación, actúa planificando rutas
- **Videojuegos**: NPCs que perciben al jugador y actúan en consecuencia

## 🚀 Instalación y Uso

### Requisitos

- Python 3.7 o superior
- No requiere dependencias externas (solo biblioteca estándar)

### Ejecución de Ejemplos

```bash
# Tutorial básico paso a paso (RECOMENDADO PARA EMPEZAR)
cd agente_inteligente/examples
python ejemplo_basico_paso_a_paso.py

# Ejemplo completo: Agentes navegando un laberinto
python ejemplo_agente_laberinto.py
```

## 🏗️ Arquitectura del Framework

```
agente_inteligente/
│
├── core/                      # Clases base y estructuras fundamentales
│   ├── agente_base.py        # Clase abstracta AgenteBase
│   └── __init__.py
│
├── agents/                    # Implementaciones de diferentes agentes
│   ├── agente_reactivo.py    # Agentes reactivos simples
│   ├── agente_objetivos.py   # Agentes basados en objetivos
│   ├── agente_utilidad.py    # Agentes basados en utilidad
│   └── __init__.py
│
├── environments/              # Entornos donde operan los agentes
│   ├── laberinto.py          # Entorno de laberinto
│   └── __init__.py
│
├── examples/                  # Ejemplos y tutoriales
│   ├── ejemplo_basico_paso_a_paso.py      # Tutorial interactivo
│   └── ejemplo_agente_laberinto.py        # Demo completa
│
└── README.md                  # Esta documentación
```

## 🧩 Tipos de Agentes

### 1️⃣ Agente Reactivo Simple

**Características:**
- Usa reglas simples: `SI (condición) ENTONCES (acción)`
- No mantiene estado interno
- Muy rápido pero limitado

**Cuándo usar:**
- Ambientes completamente observables
- Respuestas rápidas
- Problemas simples

**Ejemplo:**
```python
from agente_inteligente.agents import AgenteReactivoSimple
from agente_inteligente.core import Accion

agente = AgenteReactivoSimple("MiAgente")

# Agregar regla
def regla_si_calor(estado):
    if estado['temperatura'] > 25:
        return Accion("encender_ventilador")
    return None

agente.agregar_regla("calor", regla_si_calor)
```

### 2️⃣ Agente Reactivo Basado en Modelo

**Características:**
- Mantiene modelo interno del mundo
- Actualiza modelo con cada percepción
- Puede manejar ambientes parcialmente observables

**Cuándo usar:**
- Información parcial del entorno
- Necesidad de recordar estados previos
- Predecir efectos de acciones

### 3️⃣ Agente Basado en Objetivos

**Características:**
- Planifica secuencias de acciones
- Busca en espacio de estados
- Encuentra caminos hacia objetivos

**Algoritmos incluidos:**
- Búsqueda en Amplitud (BFS)
- Búsqueda en Profundidad (DFS)

**Cuándo usar:**
- Problemas que requieren planificación
- Cuando existe un objetivo claro
- Cuando se necesita el camino óptimo

**Ejemplo:**
```python
from agente_inteligente.agents import AgenteBasadoEnObjetivos

class MiAgentePlanificador(AgenteBasadoEnObjetivos):
    def __init__(self):
        super().__init__("Planificador", objetivo="meta")

    def planificar(self, estado_inicial):
        # Usa BFS para encontrar el mejor camino
        self.plan_actual = self.busqueda_amplitud(estado_inicial)
```

### 4️⃣ Agente Basado en Utilidad

**Características:**
- Evalúa "utilidad" de diferentes estados
- Toma decisiones óptimas
- Maneja objetivos conflictivos

**Cuándo usar:**
- Múltiples objetivos en competencia
- Necesidad de optimización
- Decisiones bajo incertidumbre

**Ejemplo:**
```python
from agente_inteligente.agents import AgenteBasadoEnUtilidad

def utilidad_distancia(estado):
    # Mayor utilidad = mejor estado
    distancia = estado['distancia_meta']
    return 100.0 / (distancia + 1)

agente = AgenteBasadoEnUtilidad(
    "Optimizador",
    funcion_utilidad=utilidad_distancia,
    horizonte_planificacion=3
)
```

### 5️⃣ Agente de Aprendizaje

**Características:**
- Aprende de la experiencia
- Implementa Q-Learning
- Explora vs. explota (epsilon-greedy)

**Cuándo usar:**
- Entorno desconocido inicialmente
- Necesidad de adaptación
- Problemas de aprendizaje por refuerzo

## 💡 Ejemplos Prácticos

### Ejemplo 1: Tutorial Básico Paso a Paso

Un tutorial interactivo que te guía en la creación de un termostato inteligente.

```bash
python examples/ejemplo_basico_paso_a_paso.py
```

**Aprenderás:**
- Conceptos fundamentales
- Crear percepciones y acciones
- Implementar un entorno simple
- Crear un agente reactivo
- El ciclo percibir-decidir-actuar

### Ejemplo 2: Navegación en Laberinto

Tres agentes diferentes resolviendo el mismo laberinto, demostrando las diferencias entre arquitecturas.

```bash
python examples/ejemplo_agente_laberinto.py
```

**Incluye:**
- Agente reactivo (reglas simples)
- Agente con planificación (BFS)
- Agente basado en utilidad (optimización)
- Comparación de desempeño

## 📖 Tutorial Paso a Paso

### Paso 1: Crear un Entorno

```python
class MiEntorno:
    def __init__(self):
        self.estado = {"valor": 0}

    def obtener_estado_agente(self, agente):
        return self.estado

    def ejecutar_accion(self, accion):
        if accion.nombre == "incrementar":
            self.estado["valor"] += 1
```

### Paso 2: Crear un Agente

```python
from agente_inteligente.agents import AgenteReactivoSimple
from agente_inteligente.core import Accion

class MiAgente(AgenteReactivoSimple):
    def __init__(self):
        super().__init__("MiAgente")

        def regla_incrementar(estado):
            if estado["valor"] < 10:
                return Accion("incrementar")
            return Accion("esperar")

        self.agregar_regla("incrementar", regla_incrementar)

    def actuar(self, accion, entorno):
        super().actuar(accion, entorno)
        entorno.ejecutar_accion(accion)
```

### Paso 3: Ejecutar el Agente

```python
# Crear entorno y agente
entorno = MiEntorno()
agente = MiAgente()

# Ejecutar ciclos
for i in range(15):
    accion = agente.ejecutar_ciclo(entorno)
    print(f"Paso {i+1}: {accion.nombre} - Valor: {entorno.estado['valor']}")

# Ver estadísticas
print(agente.obtener_estadisticas())
```

## 📋 Referencia de la API

### Clases Core

#### `AgenteBase`
Clase abstracta base para todos los agentes.

**Métodos principales:**
- `percibir(entorno)`: Obtiene percepciones del entorno
- `decidir_accion(percepcion)`: Decide qué acción tomar
- `actuar(accion, entorno)`: Ejecuta una acción
- `ejecutar_ciclo(entorno)`: Ciclo completo percibir-decidir-actuar
- `obtener_estadisticas()`: Retorna métricas de desempeño

#### `Percepcion`
Representa información sensorial.

**Atributos:**
- `datos`: Información capturada
- `timestamp`: Momento de la percepción
- `tipo`: Tipo de sensor

#### `Accion`
Representa una acción ejecutable.

**Atributos:**
- `nombre`: Identificador de la acción
- `parametros`: Diccionario de parámetros
- `costo`: Costo de ejecutar la acción

### Agentes Implementados

| Clase | Descripción | Métodos Clave |
|-------|-------------|---------------|
| `AgenteReactivoSimple` | Reglas condición-acción | `agregar_regla()` |
| `AgenteReactivoBasadoEnModelo` | Mantiene modelo del mundo | `actualizar_modelo()` |
| `AgenteBasadoEnObjetivos` | Planificación hacia objetivos | `planificar()`, `busqueda_amplitud()`, `busqueda_profundidad()` |
| `AgenteBasadoEnUtilidad` | Maximiza función de utilidad | `evaluar_accion()`, `minimax()` |
| `AgenteAprendizaje` | Aprende por refuerzo | `obtener_valor_q()`, `actualizar_valor_q()` |

### Entornos

#### `Laberinto`
Grilla 2D con muros, inicio y meta.

**Métodos principales:**
- `obtener_estado_agente(agente)`: Estado actual
- `obtener_acciones_validas()`: Acciones posibles
- `mover_agente(direccion)`: Mueve el agente
- `agente_en_meta()`: Verifica si alcanzó la meta
- `renderizar()`: Visualiza el laberinto

## 🎓 Conceptos Clave

### Ciclo de un Agente

```
┌─────────────┐
│  PERCIBIR   │  ← Observar el entorno
└──────┬──────┘
       │
       ↓
┌─────────────┐
│   DECIDIR   │  ← Procesar y elegir acción
└──────┬──────┘
       │
       ↓
┌─────────────┐
│   ACTUAR    │  ← Ejecutar la acción
└──────┬──────┘
       │
       └─────────→ (repetir)
```

### Propiedades de Entornos

- **Observable**: ¿El agente puede ver todo el estado?
- **Determinista**: ¿Las acciones tienen efectos predecibles?
- **Episódico**: ¿Las decisiones son independientes?
- **Estático**: ¿El entorno cambia mientras el agente decide?
- **Discreto**: ¿Tiempo y espacio son continuos o discretos?

### Algoritmos de Búsqueda

#### Búsqueda en Amplitud (BFS)
- Encuentra el camino más corto
- Garantiza solución óptima
- Uso: `agente.busqueda_amplitud(estado)`

#### Búsqueda en Profundidad (DFS)
- Usa menos memoria
- No garantiza camino óptimo
- Uso: `agente.busqueda_profundidad(estado, profundidad_max)`

## 🔬 Ejercicios Propuestos

1. **Modificar el Termostato**
   - Agrega histéresis para evitar cambios frecuentes
   - Implementa diferentes velocidades de ventilador

2. **Crear un Nuevo Entorno**
   - Diseña un juego simple (ej: Tic-Tac-Toe)
   - Implementa un agente que juegue

3. **Mejorar el Laberinto**
   - Agrega "tesoros" que el agente debe recolectar
   - Implementa enemigos móviles

4. **Agente de Aprendizaje**
   - Entrena un agente con Q-Learning en el laberinto
   - Compara su desempeño con los otros agentes

## 📚 Recursos Adicionales

### Libros Recomendados
- **"Artificial Intelligence: A Modern Approach"** - Russell & Norvig
- **"Reinforcement Learning: An Introduction"** - Sutton & Barto

### Cursos Online
- CS188: Introduction to Artificial Intelligence (UC Berkeley)
- Deep Reinforcement Learning (Coursera)

### Papers Fundamentales
- "A Logical Approach to Artificial Intelligence" - Genesereth & Nilsson
- "Rational Agency and Multi-Agent Systems" - Wooldridge

## 🤝 Contribuciones

Este es un proyecto educativo. Siéntete libre de:
- Reportar bugs
- Sugerir mejoras
- Agregar nuevos ejemplos
- Mejorar la documentación

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

---

**¡Feliz aprendizaje! 🚀**

*Si tienes preguntas o sugerencias, no dudes en contactar.*
