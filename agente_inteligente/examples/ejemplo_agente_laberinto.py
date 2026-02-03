"""
Ejemplo completo de agentes navegando un laberinto.

Este ejemplo demuestra cómo diferentes tipos de agentes
resuelven el mismo problema de navegación en un laberinto.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from agente_inteligente.core import Accion
from agente_inteligente.agents import (
    AgenteReactivoSimple,
    AgenteBasadoEnObjetivos,
    AgenteBasadoEnUtilidad
)
from agente_inteligente.environments import Laberinto, Posicion
from typing import Any, List
import random


class AgenteLaberintoReactivo(AgenteReactivoSimple):
    """
    Agente reactivo simple que navega el laberinto.

    Estrategia: Siempre intenta moverse hacia la meta usando reglas simples.
    No planifica, solo reacciona a su posición actual.
    """

    def __init__(self, nombre: str = "Reactivo"):
        super().__init__(nombre)

        # Regla: moverse en la dirección general de la meta
        def regla_mover_hacia_meta(estado):
            if estado is None:
                return None

            pos_actual = estado.get('posicion')
            pos_meta = estado.get('meta')
            acciones_validas = estado.get('acciones_posibles', [])

            if not acciones_validas:
                return Accion("esperar")

            # Calcular dirección preferida hacia la meta
            diff_fila = pos_meta.fila - pos_actual.fila
            diff_col = pos_meta.columna - pos_actual.columna

            # Priorizar direcciones
            direcciones_preferidas = []

            if diff_fila < 0 and 'norte' in acciones_validas:
                direcciones_preferidas.append('norte')
            elif diff_fila > 0 and 'sur' in acciones_validas:
                direcciones_preferidas.append('sur')

            if diff_col < 0 and 'oeste' in acciones_validas:
                direcciones_preferidas.append('oeste')
            elif diff_col > 0 and 'este' in acciones_validas:
                direcciones_preferidas.append('este')

            # Si hay direcciones preferidas, elegir una
            if direcciones_preferidas:
                return Accion(direcciones_preferidas[0])

            # Si no, elegir cualquier acción válida
            if acciones_validas:
                return Accion(random.choice(acciones_validas))

            return Accion("esperar")

        self.agregar_regla("mover_hacia_meta", regla_mover_hacia_meta)

    def actuar(self, accion: Accion, entorno: Laberinto) -> bool:
        """Ejecuta la acción en el laberinto."""
        super().actuar(accion, entorno)
        if accion.nombre in ['norte', 'sur', 'este', 'oeste']:
            return entorno.mover_agente(accion.nombre)
        return False


class AgenteLaberintoObjetivos(AgenteBasadoEnObjetivos):
    """
    Agente basado en objetivos que planifica el camino en el laberinto.

    Estrategia: Usa búsqueda en amplitud (BFS) para encontrar el
    camino más corto a la meta.
    """

    def __init__(self, nombre: str = "Planificador"):
        super().__init__(nombre)
        self.laberinto_ref = None

    def verificar_objetivo(self, estado: Any) -> bool:
        """Verifica si alcanzamos la meta."""
        if isinstance(estado, dict):
            return estado.get('en_meta', False)
        return False

    def planificar(self, estado_inicial: Any):
        """Planifica usando BFS."""
        if estado_inicial and 'posicion' in estado_inicial:
            self.plan_actual = self.busqueda_amplitud(estado_inicial)

    def obtener_acciones_posibles(self, estado: Any) -> List[Accion]:
        """Obtiene las acciones válidas desde un estado."""
        if isinstance(estado, dict):
            acciones_str = estado.get('acciones_posibles', [])
            return [Accion(a) for a in acciones_str]
        return []

    def aplicar_accion(self, estado: Any, accion: Accion) -> Any:
        """Simula el efecto de una acción."""
        if not isinstance(estado, dict):
            return estado

        pos_actual = estado['posicion']
        nueva_pos = None

        if accion.nombre == 'norte':
            nueva_pos = Posicion(pos_actual.fila - 1, pos_actual.columna)
        elif accion.nombre == 'sur':
            nueva_pos = Posicion(pos_actual.fila + 1, pos_actual.columna)
        elif accion.nombre == 'este':
            nueva_pos = Posicion(pos_actual.fila, pos_actual.columna + 1)
        elif accion.nombre == 'oeste':
            nueva_pos = Posicion(pos_actual.fila, pos_actual.columna - 1)
        else:
            return estado

        # Crear nuevo estado
        nuevo_estado = estado.copy()
        nuevo_estado['posicion'] = nueva_pos
        nuevo_estado['en_meta'] = (nueva_pos == estado['meta'])

        # Simular acciones válidas desde la nueva posición
        # (esto requiere acceso al laberinto)
        if self.laberinto_ref:
            pos_guardada = self.laberinto_ref.posicion_agente
            self.laberinto_ref.posicion_agente = nueva_pos
            nuevo_estado['acciones_posibles'] = self.laberinto_ref.obtener_acciones_validas()
            self.laberinto_ref.posicion_agente = pos_guardada

        return nuevo_estado

    def estado_a_str(self, estado: Any) -> str:
        """Convierte estado a string."""
        if isinstance(estado, dict) and 'posicion' in estado:
            pos = estado['posicion']
            return f"{pos.fila},{pos.columna}"
        return str(estado)

    def actuar(self, accion: Accion, entorno: Laberinto) -> bool:
        """Ejecuta la acción en el laberinto."""
        self.laberinto_ref = entorno  # Guardar referencia
        super().actuar(accion, entorno)
        if accion.nombre in ['norte', 'sur', 'este', 'oeste']:
            return entorno.mover_agente(accion.nombre)
        return False


class AgenteLaberintoUtilidad(AgenteBasadoEnUtilidad):
    """
    Agente basado en utilidad que optimiza el camino.

    Estrategia: Evalúa acciones basándose en qué tan cerca
    lo llevan de la meta (distancia Manhattan).
    """

    def __init__(self, nombre: str = "Optimizador"):
        super().__init__(nombre, horizonte_planificacion=2)
        self.laberinto_ref = None
        self.posiciones_visitadas = set()

    def funcion_utilidad(self, estado: Any) -> float:
        """
        Calcula la utilidad de un estado.

        Mayor utilidad = más cerca de la meta
        """
        if not isinstance(estado, dict):
            return 0.0

        pos = estado.get('posicion')
        meta = estado.get('meta')

        if pos == meta:
            return 1000.0  # Gran recompensa por llegar a la meta

        # Utilidad inversamente proporcional a la distancia
        distancia = pos.distancia_manhattan(meta)

        # Penalizar posiciones ya visitadas
        penalizacion = -10.0 if pos in self.posiciones_visitadas else 0.0

        return 100.0 / (distancia + 1) + penalizacion

    def obtener_acciones_posibles(self, estado: Any) -> List[Accion]:
        """Obtiene acciones válidas."""
        if isinstance(estado, dict):
            acciones_str = estado.get('acciones_posibles', [])
            return [Accion(a) for a in acciones_str]
        return []

    def aplicar_accion(self, estado: Any, accion: Accion) -> Any:
        """Simula el efecto de una acción."""
        if not isinstance(estado, dict):
            return estado

        pos_actual = estado['posicion']
        nueva_pos = None

        if accion.nombre == 'norte':
            nueva_pos = Posicion(pos_actual.fila - 1, pos_actual.columna)
        elif accion.nombre == 'sur':
            nueva_pos = Posicion(pos_actual.fila + 1, pos_actual.columna)
        elif accion.nombre == 'este':
            nueva_pos = Posicion(pos_actual.fila, pos_actual.columna + 1)
        elif accion.nombre == 'oeste':
            nueva_pos = Posicion(pos_actual.fila, pos_actual.columna - 1)
        else:
            return estado

        # Crear nuevo estado
        nuevo_estado = estado.copy()
        nuevo_estado['posicion'] = nueva_pos
        nuevo_estado['en_meta'] = (nueva_pos == estado['meta'])

        # Simular acciones válidas
        if self.laberinto_ref:
            pos_guardada = self.laberinto_ref.posicion_agente
            self.laberinto_ref.posicion_agente = nueva_pos
            nuevo_estado['acciones_posibles'] = self.laberinto_ref.obtener_acciones_validas()
            self.laberinto_ref.posicion_agente = pos_guardada

        return nuevo_estado

    def actuar(self, accion: Accion, entorno: Laberinto) -> bool:
        """Ejecuta la acción."""
        self.laberinto_ref = entorno
        self.posiciones_visitadas.add(entorno.posicion_agente)
        super().actuar(accion, entorno)
        if accion.nombre in ['norte', 'sur', 'este', 'oeste']:
            return entorno.mover_agente(accion.nombre)
        return False


def ejecutar_agente_en_laberinto(agente, laberinto, max_pasos=100, mostrar_pasos=True):
    """
    Ejecuta un agente en un laberinto.

    Args:
        agente: El agente a ejecutar
        laberinto: El laberinto donde navegar
        max_pasos: Número máximo de pasos permitidos
        mostrar_pasos: Si mostrar cada paso
    """
    print(f"\n{'='*60}")
    print(f"Ejecutando: {agente}")
    print(f"{'='*60}")

    laberinto.reiniciar()
    agente.reiniciar()

    if mostrar_pasos:
        print("\nEstado Inicial:")
        print(laberinto.renderizar())

    pasos = 0
    while pasos < max_pasos and not laberinto.agente_en_meta():
        accion = agente.ejecutar_ciclo(laberinto)
        pasos += 1

        if mostrar_pasos and pasos <= 10:  # Mostrar solo primeros 10 pasos
            print(f"\nPaso {pasos}: {accion}")
            print(laberinto.renderizar())

    # Resultado final
    print(f"\n{'='*60}")
    if laberinto.agente_en_meta():
        print(f"✓ ¡META ALCANZADA en {laberinto.movimientos_realizados} movimientos!")
    else:
        print(f"✗ No se alcanzó la meta en {max_pasos} pasos")

    print(f"\nEstadísticas finales:")
    stats = agente.obtener_estadisticas()
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print(f"\nEstado Final:")
    print(laberinto.renderizar())

    return laberinto.agente_en_meta(), laberinto.movimientos_realizados


def main():
    """Función principal - Demuestra los diferentes agentes."""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║  EJEMPLO DE AGENTES INTELIGENTES EN UN LABERINTO        ║
    ╚══════════════════════════════════════════════════════════╝

    Este ejemplo demuestra tres tipos de agentes inteligentes:

    1. AGENTE REACTIVO SIMPLE
       - Usa reglas simples (si-entonces)
       - No planifica, solo reacciona
       - Puede quedar atrapado en bucles

    2. AGENTE BASADO EN OBJETIVOS
       - Planifica usando búsqueda (BFS)
       - Encuentra el camino más corto
       - Más inteligente pero requiere más procesamiento

    3. AGENTE BASADO EN UTILIDAD
       - Optimiza usando función de utilidad
       - Considera múltiples factores
       - Balance entre exploración y optimización
    """)

    # Crear laberinto
    laberinto = Laberinto()

    # Probar diferentes agentes
    agentes = [
        AgenteLaberintoReactivo("Reactivo"),
        AgenteLaberintoObjetivos("Planificador BFS"),
        AgenteLaberintoUtilidad("Optimizador de Utilidad")
    ]

    resultados = []
    for agente in agentes:
        exito, movimientos = ejecutar_agente_en_laberinto(
            agente,
            laberinto,
            max_pasos=200,
            mostrar_pasos=False  # Cambiar a True para ver cada paso
        )
        resultados.append((agente.nombre, exito, movimientos))

    # Resumen comparativo
    print(f"\n{'='*60}")
    print("COMPARACIÓN DE AGENTES")
    print(f"{'='*60}")
    print(f"{'Agente':<30} {'Éxito':<10} {'Movimientos':<15}")
    print("-" * 60)
    for nombre, exito, movimientos in resultados:
        exito_str = "✓ Sí" if exito else "✗ No"
        print(f"{nombre:<30} {exito_str:<10} {movimientos:<15}")

    print(f"\n{'='*60}")
    print("Conclusiones:")
    print("""
    - Agentes Reactivos: Rápidos pero pueden ser ineficientes
    - Agentes con Objetivos: Encuentran soluciones óptimas mediante planificación
    - Agentes de Utilidad: Flexibles y adaptativos
    """)


if __name__ == "__main__":
    main()
