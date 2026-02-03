"""
Implementación de Agentes Reactivos Simples.

Los agentes reactivos simples seleccionan acciones basándose únicamente
en la percepción actual, sin considerar el historial de percepciones.

Son los agentes más simples pero también los más rápidos.
"""

from typing import Dict, Callable, Any
from agente_inteligente.core import AgenteBase, Percepcion, Accion, TipoAgente


class AgenteReactivoSimple(AgenteBase):
    """
    Agente Reactivo Simple.

    Este tipo de agente:
    - Actúa basándose SOLO en la percepción actual
    - No mantiene estado interno del mundo
    - Usa reglas condición-acción (if-then)
    - Es muy rápido pero limitado en ambientes complejos

    Ideal para: Termostatos, sistemas de respuesta rápida,
                ambientes completamente observables y deterministas.

    Attributes:
        reglas: Diccionario de reglas condición -> acción
    """

    def __init__(self, nombre: str, reglas: Dict[str, Callable[[Any], Accion]] = None):
        """
        Inicializa el agente reactivo simple.

        Args:
            nombre: Nombre del agente
            reglas: Diccionario que mapea condiciones a funciones que generan acciones
        """
        super().__init__(nombre, TipoAgente.REACTIVO_SIMPLE)
        self.reglas = reglas or {}

    def agregar_regla(self, condicion: str, funcion_accion: Callable[[Any], Accion]):
        """
        Agrega una regla condición-acción al agente.

        Args:
            condicion: Identificador de la condición
            funcion_accion: Función que genera una acción dado un estado
        """
        self.reglas[condicion] = funcion_accion

    def percibir(self, entorno: Any) -> Percepcion:
        """
        Obtiene la percepción actual del entorno.

        Args:
            entorno: El entorno a percibir

        Returns:
            Percepcion actual
        """
        # Obtener estado del entorno
        estado = entorno.obtener_estado_agente(self) if hasattr(entorno, 'obtener_estado_agente') else None
        return Percepcion(datos=estado, tipo="estado_entorno")

    def decidir_accion(self, percepcion: Percepcion) -> Accion:
        """
        Decide la acción usando reglas simples de condición-acción.

        El agente evalúa las reglas en orden y ejecuta la primera que coincida.

        Args:
            percepcion: Percepción actual del entorno

        Returns:
            Accion a ejecutar
        """
        estado = percepcion.datos

        # Evaluar cada regla
        for condicion, generar_accion in self.reglas.items():
            # Aplicar la regla
            accion = generar_accion(estado)
            if accion is not None:
                return accion

        # Acción por defecto si ninguna regla coincide
        return Accion("esperar", costo=0.1)

    def __str__(self):
        return f"AgenteReactivoSimple[{self.nombre}] - {len(self.reglas)} reglas"


class AgenteReactivoBasadoEnModelo(AgenteBase):
    """
    Agente Reactivo Basado en Modelo.

    Este tipo de agente:
    - Mantiene un modelo interno del mundo
    - Actualiza su modelo con cada percepción
    - Usa el modelo para tomar decisiones
    - Puede manejar ambientes parcialmente observables

    Es más complejo que el reactivo simple pero más capaz.

    Attributes:
        modelo_mundo: Representación interna del estado del mundo
        reglas: Reglas de decisión basadas en el modelo
    """

    def __init__(self, nombre: str):
        """
        Inicializa el agente reactivo basado en modelo.

        Args:
            nombre: Nombre del agente
        """
        super().__init__(nombre, TipoAgente.BASADO_EN_MODELO)
        self.modelo_mundo: Dict[str, Any] = {}

    def actualizar_modelo(self, percepcion: Percepcion, accion: Accion = None):
        """
        Actualiza el modelo interno del mundo.

        Args:
            percepcion: Nueva percepción recibida
            accion: Última acción ejecutada (opcional)
        """
        # Actualizar el modelo basándose en la percepción y la acción
        if percepcion.datos:
            self.modelo_mundo.update(percepcion.datos)

        # También podemos predecir efectos de acciones
        if accion:
            self.modelo_mundo['ultima_accion'] = accion.nombre

    def percibir(self, entorno: Any) -> Percepcion:
        """
        Obtiene percepción del entorno.

        Args:
            entorno: El entorno a percibir

        Returns:
            Percepcion actual
        """
        estado = entorno.obtener_estado_agente(self) if hasattr(entorno, 'obtener_estado_agente') else {}
        return Percepcion(datos=estado, tipo="estado_con_modelo")

    def decidir_accion(self, percepcion: Percepcion) -> Accion:
        """
        Decide acción basándose en el modelo interno.

        Args:
            percepcion: Percepción actual

        Returns:
            Accion a ejecutar
        """
        # Actualizar modelo con la nueva percepción
        ultima_accion = self.acciones_historial[-1] if self.acciones_historial else None
        self.actualizar_modelo(percepcion, ultima_accion)

        # Decidir basándose en el modelo completo
        # (esto se implementa en subclases específicas)
        return Accion("esperar")

    def __str__(self):
        return f"AgenteReactivoBasadoEnModelo[{self.nombre}] - Modelo: {len(self.modelo_mundo)} estados"
