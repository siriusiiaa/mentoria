"""
Implementación de Agentes Basados en Utilidad.

Los agentes basados en utilidad toman decisiones óptimas considerando
la "utilidad" o valor esperado de diferentes cursos de acción.
"""

from typing import Callable, Any, List, Tuple
from agente_inteligente.core import AgenteBase, Percepcion, Accion, TipoAgente


class AgenteBasadoEnUtilidad(AgenteBase):
    """
    Agente Basado en Utilidad.

    Este tipo de agente:
    - Evalúa la "utilidad" (valor) de diferentes estados
    - Toma decisiones que maximizan la utilidad esperada
    - Puede manejar objetivos conflictivos
    - Es el más general y flexible

    La función de utilidad asigna un valor numérico a cada estado,
    representando qué tan "deseable" es ese estado.

    Attributes:
        funcion_utilidad: Función que evalúa estados
        horizonte_planificacion: Cuántos pasos adelante considerar
    """

    def __init__(
        self,
        nombre: str,
        funcion_utilidad: Callable[[Any], float] = None,
        horizonte_planificacion: int = 3
    ):
        """
        Inicializa el agente basado en utilidad.

        Args:
            nombre: Nombre del agente
            funcion_utilidad: Función que asigna utilidad a estados
            horizonte_planificacion: Profundidad de búsqueda
        """
        super().__init__(nombre, TipoAgente.BASADO_EN_UTILIDAD)
        self.funcion_utilidad = funcion_utilidad or self.utilidad_por_defecto
        self.horizonte_planificacion = horizonte_planificacion

    def utilidad_por_defecto(self, estado: Any) -> float:
        """
        Función de utilidad por defecto.

        Args:
            estado: Estado a evaluar

        Returns:
            Utilidad del estado (0.0 por defecto)
        """
        return 0.0

    def percibir(self, entorno: Any) -> Percepcion:
        """
        Obtiene percepción del entorno.

        Args:
            entorno: El entorno a percibir

        Returns:
            Percepcion actual
        """
        estado = entorno.obtener_estado_agente(self) if hasattr(entorno, 'obtener_estado_agente') else None
        return Percepcion(datos=estado, tipo="estado_para_utilidad")

    def decidir_accion(self, percepcion: Percepcion) -> Accion:
        """
        Decide la acción que maximiza la utilidad esperada.

        Evalúa todas las acciones posibles y elige la que lleva
        al estado de mayor utilidad.

        Args:
            percepcion: Percepción actual

        Returns:
            Accion que maximiza la utilidad
        """
        estado_actual = percepcion.datos

        # Obtener todas las acciones posibles
        acciones_posibles = self.obtener_acciones_posibles(estado_actual)

        if not acciones_posibles:
            return Accion("esperar", costo=0.1)

        # Evaluar cada acción
        mejor_accion = None
        mejor_utilidad = float('-inf')

        for accion in acciones_posibles:
            # Calcular utilidad esperada de esta acción
            utilidad = self.evaluar_accion(estado_actual, accion)

            if utilidad > mejor_utilidad:
                mejor_utilidad = utilidad
                mejor_accion = accion

        return mejor_accion if mejor_accion else Accion("esperar")

    def evaluar_accion(self, estado: Any, accion: Accion) -> float:
        """
        Evalúa la utilidad esperada de una acción.

        Simula el efecto de la acción y evalúa el estado resultante.

        Args:
            estado: Estado actual
            accion: Acción a evaluar

        Returns:
            Utilidad esperada de ejecutar la acción
        """
        # Simular el resultado de la acción
        nuevo_estado = self.aplicar_accion(estado, accion)

        # Si queremos mirar más adelante (planificación a futuro)
        if self.horizonte_planificacion > 1:
            return self.minimax(nuevo_estado, self.horizonte_planificacion - 1)
        else:
            # Utilidad inmediata menos el costo de la acción
            return self.funcion_utilidad(nuevo_estado) - accion.costo

    def minimax(self, estado: Any, profundidad: int) -> float:
        """
        Algoritmo minimax para evaluar estados futuros.

        Args:
            estado: Estado a evaluar
            profundidad: Profundidad restante de búsqueda

        Returns:
            Mejor utilidad esperada desde este estado
        """
        if profundidad == 0:
            return self.funcion_utilidad(estado)

        acciones = self.obtener_acciones_posibles(estado)
        if not acciones:
            return self.funcion_utilidad(estado)

        # Maximizar utilidad
        mejor_utilidad = float('-inf')
        for accion in acciones:
            nuevo_estado = self.aplicar_accion(estado, accion)
            utilidad = self.minimax(nuevo_estado, profundidad - 1) - accion.costo
            mejor_utilidad = max(mejor_utilidad, utilidad)

        return mejor_utilidad

    def obtener_acciones_posibles(self, estado: Any) -> List[Accion]:
        """
        Obtiene las acciones posibles desde un estado.

        Debe ser implementado por subclases específicas del dominio.

        Args:
            estado: Estado actual

        Returns:
            Lista de acciones posibles
        """
        return []

    def aplicar_accion(self, estado: Any, accion: Accion) -> Any:
        """
        Simula el efecto de aplicar una acción.

        Debe ser implementado por subclases específicas del dominio.

        Args:
            estado: Estado actual
            accion: Acción a aplicar

        Returns:
            Nuevo estado resultante
        """
        return estado

    def __str__(self):
        return f"AgenteBasadoEnUtilidad[{self.nombre}] - Horizonte: {self.horizonte_planificacion}"


class AgenteAprendizaje(AgenteBasadoEnUtilidad):
    """
    Agente que aprende de la experiencia.

    Este agente mejora su desempeño con el tiempo mediante:
    - Aprendizaje por refuerzo
    - Actualización de la función de utilidad
    - Exploración vs. explotación

    Attributes:
        tasa_aprendizaje: Qué tan rápido aprende el agente
        factor_exploracion: Probabilidad de explorar vs. explotar
        tabla_q: Tabla Q para Q-learning (estado-acción -> valor)
    """

    def __init__(
        self,
        nombre: str,
        tasa_aprendizaje: float = 0.1,
        factor_descuento: float = 0.9,
        factor_exploracion: float = 0.1
    ):
        """
        Inicializa el agente de aprendizaje.

        Args:
            nombre: Nombre del agente
            tasa_aprendizaje: Alpha en Q-learning (0-1)
            factor_descuento: Gamma en Q-learning (0-1)
            factor_exploracion: Epsilon para epsilon-greedy (0-1)
        """
        super().__init__(nombre)
        self.tasa_aprendizaje = tasa_aprendizaje
        self.factor_descuento = factor_descuento
        self.factor_exploracion = factor_exploracion
        self.tabla_q: dict = {}  # (estado, accion) -> valor_q

    def obtener_valor_q(self, estado: Any, accion: Accion) -> float:
        """
        Obtiene el valor Q de un par estado-acción.

        Args:
            estado: Estado actual
            accion: Acción a evaluar

        Returns:
            Valor Q (utilidad esperada)
        """
        clave = (str(estado), accion.nombre)
        return self.tabla_q.get(clave, 0.0)

    def actualizar_valor_q(
        self,
        estado: Any,
        accion: Accion,
        recompensa: float,
        nuevo_estado: Any
    ):
        """
        Actualiza el valor Q usando la ecuación de Q-learning.

        Q(s,a) = Q(s,a) + α[r + γ*max(Q(s',a')) - Q(s,a)]

        Args:
            estado: Estado anterior
            accion: Acción ejecutada
            recompensa: Recompensa recibida
            nuevo_estado: Estado resultante
        """
        clave = (str(estado), accion.nombre)
        q_actual = self.obtener_valor_q(estado, accion)

        # Calcular máximo Q del nuevo estado
        acciones_nuevas = self.obtener_acciones_posibles(nuevo_estado)
        max_q_nuevo = max(
            [self.obtener_valor_q(nuevo_estado, a) for a in acciones_nuevas],
            default=0.0
        )

        # Actualizar usando la fórmula de Q-learning
        nuevo_q = q_actual + self.tasa_aprendizaje * (
            recompensa + self.factor_descuento * max_q_nuevo - q_actual
        )

        self.tabla_q[clave] = nuevo_q

    def decidir_accion(self, percepcion: Percepcion) -> Accion:
        """
        Decide acción usando estrategia epsilon-greedy.

        Con probabilidad epsilon explora (acción aleatoria),
        con probabilidad 1-epsilon explota (mejor acción conocida).

        Args:
            percepcion: Percepción actual

        Returns:
            Accion seleccionada
        """
        import random

        estado = percepcion.datos
        acciones = self.obtener_acciones_posibles(estado)

        if not acciones:
            return Accion("esperar")

        # Exploración vs. Explotación
        if random.random() < self.factor_exploracion:
            # Explorar: acción aleatoria
            return random.choice(acciones)
        else:
            # Explotar: mejor acción según Q
            return max(acciones, key=lambda a: self.obtener_valor_q(estado, a))

    def __str__(self):
        return f"AgenteAprendizaje[{self.nombre}] - Q-entries: {len(self.tabla_q)}"
