"""
Framework de Agentes Inteligentes

Un framework educativo para aprender sobre agentes inteligentes
mediante ejemplos prácticos y bien documentados.

Módulos principales:
- core: Clases base y estructuras fundamentales
- agents: Implementaciones de diferentes tipos de agentes
- environments: Entornos donde los agentes pueden operar
- examples: Ejemplos prácticos y tutoriales

Autor: MentorIA
Versión: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "MentorIA"

from .core import AgenteBase, Percepcion, Accion, TipoAgente
from .agents import (
    AgenteReactivoSimple,
    AgenteReactivoBasadoEnModelo,
    AgenteBasadoEnObjetivos,
    AgenteBasadoEnUtilidad,
    AgenteAprendizaje
)
from .environments import Laberinto, Posicion

__all__ = [
    'AgenteBase',
    'Percepcion',
    'Accion',
    'TipoAgente',
    'AgenteReactivoSimple',
    'AgenteReactivoBasadoEnModelo',
    'AgenteBasadoEnObjetivos',
    'AgenteBasadoEnUtilidad',
    'AgenteAprendizaje',
    'Laberinto',
    'Posicion'
]
