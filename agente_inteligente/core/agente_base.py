"""
Módulo base para la creación de Agentes Inteligentes.

Este módulo proporciona las clases base y abstractas para construir diferentes
tipos de agentes inteligentes siguiendo la arquitectura estándar de IA.
"""

from abc import ABC, abstractmethod
from typing import Any, List, Dict, Optional
from dataclasses import dataclass
from enum import Enum


class TipoAgente(Enum):
    """Tipos de agentes inteligentes según su arquitectura."""
    REACTIVO_SIMPLE = "reactivo_simple"
    BASADO_EN_MODELO = "basado_en_modelo"
    BASADO_EN_OBJETIVOS = "basado_en_objetivos"
    BASADO_EN_UTILIDAD = "basado_en_utilidad"


@dataclass
class Percepcion:
    """
    Representa una percepción del agente desde el entorno.

    Attributes:
        datos: Información sensorial capturada
        timestamp: Momento de la percepción
        tipo: Tipo de sensor o percepción
    """
    datos: Any
    timestamp: float = 0.0
    tipo: str = "general"

    def __str__(self):
        return f"Percepción[{self.tipo}]: {self.datos}"


@dataclass
class Accion:
    """
    Representa una acción que el agente puede ejecutar.

    Attributes:
        nombre: Identificador de la acción
        parametros: Parámetros adicionales para la acción
        costo: Costo o esfuerzo de ejecutar la acción
    """
    nombre: str
    parametros: Dict[str, Any] = None
    costo: float = 1.0

    def __post_init__(self):
        if self.parametros is None:
            self.parametros = {}

    def __str__(self):
        return f"Acción: {self.nombre} {self.parametros}"


class AgenteBase(ABC):
    """
    Clase abstracta base para todos los agentes inteligentes.

    Un agente inteligente es cualquier entidad que:
    1. Percibe su entorno a través de sensores
    2. Actúa sobre el entorno a través de actuadores
    3. Tiene un objetivo o función de utilidad
    4. Puede tener memoria de percepciones pasadas

    Attributes:
        nombre: Identificador del agente
        tipo: Tipo de arquitectura del agente
        percepciones_historial: Lista de percepciones pasadas
        acciones_historial: Lista de acciones ejecutadas
        objetivo_alcanzado: Indica si el agente logró su objetivo
    """

    def __init__(self, nombre: str, tipo: TipoAgente):
        """
        Inicializa el agente base.

        Args:
            nombre: Nombre identificador del agente
            tipo: Tipo de arquitectura del agente
        """
        self.nombre = nombre
        self.tipo = tipo
        self.percepciones_historial: List[Percepcion] = []
        self.acciones_historial: List[Accion] = []
        self.objetivo_alcanzado = False
        self.estado_interno: Dict[str, Any] = {}
        self.pasos_ejecutados = 0

    @abstractmethod
    def percibir(self, entorno: Any) -> Percepcion:
        """
        Obtiene percepciones del entorno.

        Args:
            entorno: El entorno donde se encuentra el agente

        Returns:
            Percepcion: Información sensorial capturada
        """
        pass

    @abstractmethod
    def decidir_accion(self, percepcion: Percepcion) -> Accion:
        """
        Decide qué acción tomar basándose en la percepción actual.

        Este es el método central que implementa la "inteligencia" del agente.

        Args:
            percepcion: La percepción actual del entorno

        Returns:
            Accion: La acción que el agente decide ejecutar
        """
        pass

    def actuar(self, accion: Accion, entorno: Any) -> bool:
        """
        Ejecuta una acción en el entorno.

        Args:
            accion: La acción a ejecutar
            entorno: El entorno donde actuar

        Returns:
            bool: True si la acción fue exitosa, False en caso contrario
        """
        self.acciones_historial.append(accion)
        self.pasos_ejecutados += 1
        return True

    def ejecutar_ciclo(self, entorno: Any) -> Accion:
        """
        Ejecuta un ciclo completo de percepción-decisión-acción.

        Este es el ciclo fundamental de todo agente inteligente:
        1. Percibe el entorno
        2. Decide qué hacer
        3. Actúa en consecuencia

        Args:
            entorno: El entorno donde opera el agente

        Returns:
            Accion: La acción ejecutada
        """
        # 1. Percibir
        percepcion = self.percibir(entorno)
        self.percepciones_historial.append(percepcion)

        # 2. Decidir
        accion = self.decidir_accion(percepcion)

        # 3. Actuar
        self.actuar(accion, entorno)

        return accion

    def reiniciar(self):
        """Reinicia el estado del agente."""
        self.percepciones_historial = []
        self.acciones_historial = []
        self.objetivo_alcanzado = False
        self.estado_interno = {}
        self.pasos_ejecutados = 0

    def obtener_estadisticas(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas del desempeño del agente.

        Returns:
            Dict con métricas de desempeño
        """
        return {
            "nombre": self.nombre,
            "tipo": self.tipo.value,
            "pasos_ejecutados": self.pasos_ejecutados,
            "objetivo_alcanzado": self.objetivo_alcanzado,
            "total_percepciones": len(self.percepciones_historial),
            "total_acciones": len(self.acciones_historial)
        }

    def __str__(self):
        return f"Agente[{self.nombre}] - Tipo: {self.tipo.value}"
