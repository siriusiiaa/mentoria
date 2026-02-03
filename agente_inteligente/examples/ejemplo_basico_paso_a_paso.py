"""
EJEMPLO BÁSICO PASO A PASO: Creación de un Agente Inteligente

Este tutorial te guía paso a paso en la creación de tu primer agente inteligente.
Aprenderás los conceptos fundamentales y cómo implementarlos.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))


# ============================================================================
# PASO 1: Entender qué es un Agente Inteligente
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                PASO 1: ¿Qué es un Agente Inteligente?                   ║
╚══════════════════════════════════════════════════════════════════════════╝

Un AGENTE INTELIGENTE es cualquier entidad que:

  1. PERCIBE su entorno mediante SENSORES
  2. ACTÚA sobre el entorno mediante ACTUADORES
  3. Tiene un OBJETIVO o función que maximizar
  4. Toma DECISIONES autónomas

Ejemplos cotidianos:
  - Un termostato (percibe temperatura, actúa encendiendo/apagando calefacción)
  - Un robot aspiradora (percibe obstáculos, actúa moviéndose)
  - Un asistente virtual (percibe voz, actúa respondiendo)

Componentes clave:
  - Percepciones: Información del entorno
  - Acciones: Lo que el agente puede hacer
  - Función de decisión: Cómo elegir qué hacer
""")

input("Presiona ENTER para continuar...")


# ============================================================================
# PASO 2: Crear las Estructuras Básicas
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                PASO 2: Estructuras Básicas de un Agente                 ║
╚══════════════════════════════════════════════════════════════════════════╝
""")

from agente_inteligente.core import Percepcion, Accion

# Crear una percepción
percepcion = Percepcion(
    datos={"temperatura": 22, "humedad": 60},
    tipo="sensor_ambiental"
)

print("Ejemplo de PERCEPCIÓN:")
print(f"  {percepcion}")
print(f"  Datos: {percepcion.datos}")

# Crear una acción
accion = Accion(
    nombre="encender_ventilador",
    parametros={"velocidad": "media"},
    costo=1.0
)

print("\nEjemplo de ACCIÓN:")
print(f"  {accion}")
print(f"  Parámetros: {accion.parametros}")

input("\nPresiona ENTER para continuar...")


# ============================================================================
# PASO 3: Crear un Entorno Simple
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                   PASO 3: Crear un Entorno Simple                       ║
╚══════════════════════════════════════════════════════════════════════════╝

Un ENTORNO es el "mundo" donde el agente opera.
Vamos a crear un entorno simple: una habitación con temperatura.
""")


class HabitacionSimple:
    """Entorno simple: una habitación con temperatura."""

    def __init__(self, temperatura_inicial=20):
        self.temperatura = temperatura_inicial
        self.temperatura_objetivo = 22
        self.ventilador_encendido = False

    def obtener_estado_agente(self, agente):
        """El agente percibe la temperatura actual."""
        return {
            'temperatura': self.temperatura,
            'objetivo': self.temperatura_objetivo,
            'ventilador': self.ventilador_encendido
        }

    def ejecutar_accion(self, accion):
        """Ejecuta una acción en el entorno."""
        if accion.nombre == "encender_ventilador":
            self.ventilador_encendido = True
            self.temperatura -= 0.5
            print(f"  → Ventilador encendido. Temperatura: {self.temperatura}°C")
        elif accion.nombre == "apagar_ventilador":
            self.ventilador_encendido = False
            self.temperatura += 0.5
            print(f"  → Ventilador apagado. Temperatura: {self.temperatura}°C")
        elif accion.nombre == "esperar":
            # La temperatura tiende a subir ligeramente
            if not self.ventilador_encendido:
                self.temperatura += 0.1
            print(f"  → Esperando... Temperatura: {self.temperatura:.1f}°C")


# Crear entorno
habitacion = HabitacionSimple(temperatura_inicial=25)
print(f"\nEntorno creado:")
print(f"  Temperatura inicial: {habitacion.temperatura}°C")
print(f"  Temperatura objetivo: {habitacion.temperatura_objetivo}°C")

input("\nPresiona ENTER para continuar...")


# ============================================================================
# PASO 4: Crear un Agente Reactivo Simple
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════╗
║              PASO 4: Crear un Agente Reactivo Simple                    ║
╚══════════════════════════════════════════════════════════════════════════╝

Un AGENTE REACTIVO SIMPLE usa reglas:
  SI (condición) ENTONCES (acción)

Es el tipo más simple de agente. No planifica ni recuerda el pasado.
""")

from agente_inteligente.agents import AgenteReactivoSimple


class TermostatoInteligente(AgenteReactivoSimple):
    """Agente que controla la temperatura de una habitación."""

    def __init__(self):
        super().__init__("Termostato")

        # Definir reglas simples
        def regla_muy_caliente(estado):
            if estado and estado['temperatura'] > estado['objetivo'] + 1:
                return Accion("encender_ventilador")
            return None

        def regla_muy_frio(estado):
            if estado and estado['temperatura'] < estado['objetivo'] - 1:
                return Accion("apagar_ventilador")
            return None

        def regla_temperatura_ok(estado):
            return Accion("esperar", costo=0.1)

        # Agregar reglas (se evalúan en orden)
        self.agregar_regla("muy_caliente", regla_muy_caliente)
        self.agregar_regla("muy_frio", regla_muy_frio)
        self.agregar_regla("ok", regla_temperatura_ok)

    def actuar(self, accion, entorno):
        """Ejecuta la acción en el entorno."""
        super().actuar(accion, entorno)
        entorno.ejecutar_accion(accion)


# Crear y ejecutar el agente
agente = TermostatoInteligente()
print("\nAgente creado:")
print(f"  Tipo: {agente.tipo.value}")
print(f"  Reglas: {len(agente.reglas)}")

print("\nEjecutando agente por 10 ciclos:")
print("-" * 60)

for i in range(10):
    print(f"\nCiclo {i+1}:")
    accion = agente.ejecutar_ciclo(habitacion)
    print(f"  Decisión: {accion.nombre}")

print("\n" + "=" * 60)
print("Resultado final:")
print(f"  Temperatura: {habitacion.temperatura:.1f}°C")
print(f"  Objetivo: {habitacion.temperatura_objetivo}°C")
print(f"  Diferencia: {abs(habitacion.temperatura - habitacion.temperatura_objetivo):.1f}°C")

input("\nPresiona ENTER para continuar...")


# ============================================================================
# PASO 5: Entender la Arquitectura del Agente
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════╗
║               PASO 5: Arquitectura del Agente                           ║
╚══════════════════════════════════════════════════════════════════════════╝

CICLO FUNDAMENTAL de un agente:

  ┌─────────────┐
  │  PERCIBIR   │  ← El agente observa el entorno
  └──────┬──────┘
         │
         ↓
  ┌─────────────┐
  │   DECIDIR   │  ← Procesa información y decide qué hacer
  └──────┬──────┘
         │
         ↓
  ┌─────────────┐
  │   ACTUAR    │  ← Ejecuta la acción en el entorno
  └──────┬──────┘
         │
         └─────────→ (volver a PERCIBIR)


TIPOS de agentes (de simple a complejo):

  1. REACTIVO SIMPLE
     • Reglas condición-acción
     • No tiene memoria
     • Muy rápido
     • Ejemplo: Termostato

  2. REACTIVO CON MODELO
     • Mantiene modelo del mundo
     • Maneja información parcial
     • Ejemplo: Robot con mapa

  3. BASADO EN OBJETIVOS
     • Planifica para alcanzar metas
     • Búsqueda en espacio de estados
     • Ejemplo: GPS, juegos de estrategia

  4. BASADO EN UTILIDAD
     • Optimiza función de utilidad
     • Maneja objetivos conflictivos
     • Ejemplo: Trading automático

  5. APRENDIZAJE
     • Mejora con experiencia
     • Adaptativo
     • Ejemplo: AlphaGo, ChatGPT
""")

# Mostrar estadísticas del agente
print("\nEstadísticas de nuestro agente:")
stats = agente.obtener_estadisticas()
for key, value in stats.items():
    print(f"  {key}: {value}")

input("\nPresiona ENTER para continuar...")


# ============================================================================
# PASO 6: Resumen y Próximos Pasos
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                    PASO 6: Resumen y Próximos Pasos                     ║
╚══════════════════════════════════════════════════════════════════════════╝

¡Felicidades! Has creado tu primer agente inteligente.

LO QUE APRENDISTE:
  ✓ Qué es un agente inteligente
  ✓ Componentes básicos: Percepción y Acción
  ✓ Cómo crear un entorno
  ✓ Implementar un agente reactivo simple
  ✓ El ciclo percibir-decidir-actuar
  ✓ Diferentes arquitecturas de agentes

PRÓXIMOS PASOS:

  1. Experimenta con el código:
     • Modifica las reglas del termostato
     • Cambia los umbrales de temperatura
     • Agrega nuevas acciones

  2. Prueba el ejemplo del laberinto:
     $ python ejemplo_agente_laberinto.py

  3. Estudia los diferentes tipos de agentes:
     • agents/agente_reactivo.py
     • agents/agente_objetivos.py
     • agents/agente_utilidad.py

  4. Crea tu propio entorno y agente:
     • Piensa en un problema que te interese
     • Define las percepciones y acciones
     • Implementa las reglas de decisión

RECURSOS ADICIONALES:
  • Libro: "Artificial Intelligence: A Modern Approach" (Russell & Norvig)
  • Curso: CS188 de UC Berkeley
  • Documentación del código en: agente_inteligente/

═══════════════════════════════════════════════════════════════════════════

                        ¡Buen viaje en tu aprendizaje de IA!

═══════════════════════════════════════════════════════════════════════════
""")
