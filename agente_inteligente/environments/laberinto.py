"""
Entorno de Laberinto para probar agentes inteligentes.

Un laberinto es un ambiente ideal para demostrar diferentes
tipos de agentes porque requiere:
- Percepción del entorno
- Planificación (encontrar el camino)
- Toma de decisiones
- Memoria (para no repetir caminos)
"""

from typing import Tuple, List, Optional, Set
from dataclasses import dataclass
from enum import Enum


class TipoCelda(Enum):
    """Tipos de celdas en el laberinto."""
    VACIO = " "
    MURO = "#"
    INICIO = "S"
    META = "G"
    VISITADO = "."
    AGENTE = "A"


@dataclass
class Posicion:
    """Representa una posición en el laberinto."""
    fila: int
    columna: int

    def __eq__(self, other):
        if not isinstance(other, Posicion):
            return False
        return self.fila == other.fila and self.columna == other.columna

    def __hash__(self):
        return hash((self.fila, self.columna))

    def __str__(self):
        return f"({self.fila}, {self.columna})"

    def distancia_manhattan(self, other: 'Posicion') -> int:
        """Calcula la distancia Manhattan a otra posición."""
        return abs(self.fila - other.fila) + abs(self.columna - other.columna)


class Laberinto:
    """
    Entorno de laberinto donde los agentes pueden navegar.

    El laberinto es una grilla 2D con:
    - Muros (#): Obstáculos que no se pueden atravesar
    - Espacios vacíos ( ): Donde el agente puede moverse
    - Inicio (S): Posición inicial del agente
    - Meta (G): Objetivo a alcanzar

    Attributes:
        grilla: Representación 2D del laberinto
        posicion_agente: Posición actual del agente
        posicion_inicio: Posición inicial
        posicion_meta: Posición objetivo
        celdas_visitadas: Conjunto de posiciones visitadas
        movimientos_realizados: Contador de movimientos
    """

    def __init__(self, grilla: List[List[str]] = None):
        """
        Inicializa el laberinto.

        Args:
            grilla: Matriz 2D representando el laberinto.
                   Si es None, se crea un laberinto por defecto.
        """
        if grilla is None:
            grilla = self.crear_laberinto_por_defecto()

        self.grilla = [fila[:] for fila in grilla]  # Copia profunda
        self.alto = len(self.grilla)
        self.ancho = len(self.grilla[0]) if self.alto > 0 else 0

        # Encontrar posiciones especiales
        self.posicion_inicio = self._encontrar_celda(TipoCelda.INICIO.value)
        self.posicion_meta = self._encontrar_celda(TipoCelda.META.value)
        self.posicion_agente = Posicion(self.posicion_inicio.fila, self.posicion_inicio.columna)

        self.celdas_visitadas: Set[Posicion] = {self.posicion_agente}
        self.movimientos_realizados = 0

    @staticmethod
    def crear_laberinto_por_defecto() -> List[List[str]]:
        """
        Crea un laberinto de ejemplo.

        Returns:
            Matriz representando el laberinto
        """
        return [
            ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
            ['#', 'S', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#'],
            ['#', ' ', '#', ' ', '#', ' ', '#', '#', ' ', '#'],
            ['#', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', '#'],
            ['#', ' ', '#', '#', '#', '#', ' ', '#', ' ', '#'],
            ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
            ['#', '#', '#', ' ', '#', '#', '#', '#', ' ', '#'],
            ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
            ['#', ' ', '#', '#', '#', ' ', '#', '#', 'G', '#'],
            ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
        ]

    def _encontrar_celda(self, simbolo: str) -> Posicion:
        """
        Encuentra la posición de una celda especial.

        Args:
            simbolo: Símbolo a buscar ('S', 'G', etc.)

        Returns:
            Posición de la celda
        """
        for i, fila in enumerate(self.grilla):
            for j, celda in enumerate(fila):
                if celda == simbolo:
                    return Posicion(i, j)
        return Posicion(0, 0)

    def obtener_estado_agente(self, agente) -> dict:
        """
        Obtiene el estado actual desde la perspectiva del agente.

        Args:
            agente: El agente que solicita el estado

        Returns:
            Diccionario con información del estado
        """
        return {
            'posicion': self.posicion_agente,
            'meta': self.posicion_meta,
            'movimientos': self.movimientos_realizados,
            'en_meta': self.posicion_agente == self.posicion_meta,
            'acciones_posibles': self.obtener_acciones_validas()
        }

    def obtener_acciones_validas(self) -> List[str]:
        """
        Obtiene las acciones válidas desde la posición actual.

        Returns:
            Lista de direcciones válidas ('norte', 'sur', 'este', 'oeste')
        """
        acciones = []
        pos = self.posicion_agente

        # Verificar cada dirección
        direcciones = {
            'norte': Posicion(pos.fila - 1, pos.columna),
            'sur': Posicion(pos.fila + 1, pos.columna),
            'este': Posicion(pos.fila, pos.columna + 1),
            'oeste': Posicion(pos.fila, pos.columna - 1)
        }

        for direccion, nueva_pos in direcciones.items():
            if self.es_posicion_valida(nueva_pos):
                acciones.append(direccion)

        return acciones

    def es_posicion_valida(self, pos: Posicion) -> bool:
        """
        Verifica si una posición es válida (dentro del laberinto y no es muro).

        Args:
            pos: Posición a verificar

        Returns:
            True si la posición es válida
        """
        if pos.fila < 0 or pos.fila >= self.alto:
            return False
        if pos.columna < 0 or pos.columna >= self.ancho:
            return False
        return self.grilla[pos.fila][pos.columna] != TipoCelda.MURO.value

    def mover_agente(self, direccion: str) -> bool:
        """
        Mueve el agente en una dirección.

        Args:
            direccion: Dirección del movimiento ('norte', 'sur', 'este', 'oeste')

        Returns:
            True si el movimiento fue exitoso
        """
        pos_actual = self.posicion_agente
        nueva_pos = None

        if direccion == 'norte':
            nueva_pos = Posicion(pos_actual.fila - 1, pos_actual.columna)
        elif direccion == 'sur':
            nueva_pos = Posicion(pos_actual.fila + 1, pos_actual.columna)
        elif direccion == 'este':
            nueva_pos = Posicion(pos_actual.fila, pos_actual.columna + 1)
        elif direccion == 'oeste':
            nueva_pos = Posicion(pos_actual.fila, pos_actual.columna - 1)
        else:
            return False

        if self.es_posicion_valida(nueva_pos):
            self.posicion_agente = nueva_pos
            self.celdas_visitadas.add(nueva_pos)
            self.movimientos_realizados += 1
            return True

        return False

    def agente_en_meta(self) -> bool:
        """
        Verifica si el agente alcanzó la meta.

        Returns:
            True si el agente está en la meta
        """
        return self.posicion_agente == self.posicion_meta

    def reiniciar(self):
        """Reinicia el laberinto al estado inicial."""
        self.posicion_agente = Posicion(self.posicion_inicio.fila, self.posicion_inicio.columna)
        self.celdas_visitadas = {self.posicion_agente}
        self.movimientos_realizados = 0

    def renderizar(self, mostrar_visitadas: bool = True) -> str:
        """
        Crea una representación visual del laberinto.

        Args:
            mostrar_visitadas: Si mostrar las celdas visitadas

        Returns:
            String con el laberinto dibujado
        """
        resultado = []
        resultado.append("\n┌" + "─" * (self.ancho * 2) + "┐")

        for i, fila in enumerate(self.grilla):
            linea = "│"
            for j, celda in enumerate(fila):
                pos = Posicion(i, j)

                if pos == self.posicion_agente:
                    linea += "A "
                elif pos == self.posicion_meta:
                    linea += "G "
                elif pos == self.posicion_inicio:
                    linea += "S "
                elif celda == TipoCelda.MURO.value:
                    linea += "█ "
                elif mostrar_visitadas and pos in self.celdas_visitadas:
                    linea += "· "
                else:
                    linea += "  "

            linea += "│"
            resultado.append(linea)

        resultado.append("└" + "─" * (self.ancho * 2) + "┘")
        resultado.append(f"Movimientos: {self.movimientos_realizados}")

        return "\n".join(resultado)

    def __str__(self):
        return self.renderizar()
