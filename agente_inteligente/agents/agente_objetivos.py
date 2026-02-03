"""
Implementación de Agentes Basados en Objetivos.

Los agentes basados en objetivos planifican secuencias de acciones
para alcanzar un objetivo específico. Consideran el futuro y las
consecuencias de sus acciones.
"""

from typing import List, Callable, Any, Optional, Tuple
from collections import deque
from agente_inteligente.core import AgenteBase, Percepcion, Accion, TipoAgente


class AgenteBasadoEnObjetivos(AgenteBase):
    """
    Agente Basado en Objetivos.

    Este tipo de agente:
    - Tiene un objetivo explícito a alcanzar
    - Planifica secuencias de acciones
    - Busca en el espacio de estados
    - Puede usar diferentes algoritmos de búsqueda

    Es más flexible que los agentes reactivos y puede manejar
    situaciones nuevas si puede planificar.

    Attributes:
        objetivo: Estado objetivo a alcanzar
        plan_actual: Secuencia de acciones planificadas
        funcion_objetivo: Función que verifica si se alcanzó el objetivo
    """

    def __init__(
        self,
        nombre: str,
        objetivo: Any = None,
        funcion_objetivo: Callable[[Any], bool] = None
    ):
        """
        Inicializa el agente basado en objetivos.

        Args:
            nombre: Nombre del agente
            objetivo: Estado objetivo a alcanzar
            funcion_objetivo: Función que determina si se alcanzó el objetivo
        """
        super().__init__(nombre, TipoAgente.BASADO_EN_OBJETIVOS)
        self.objetivo = objetivo
        self.funcion_objetivo = funcion_objetivo or (lambda estado: estado == objetivo)
        self.plan_actual: List[Accion] = []

    def percibir(self, entorno: Any) -> Percepcion:
        """
        Obtiene percepción del entorno.

        Args:
            entorno: El entorno a percibir

        Returns:
            Percepcion actual
        """
        estado = entorno.obtener_estado_agente(self) if hasattr(entorno, 'obtener_estado_agente') else None
        return Percepcion(datos=estado, tipo="estado_para_planificar")

    def decidir_accion(self, percepcion: Percepcion) -> Accion:
        """
        Decide acción mediante planificación hacia el objetivo.

        Si no hay plan o el plan falló, crea un nuevo plan.
        Si hay plan, ejecuta el siguiente paso.

        Args:
            percepcion: Percepción actual

        Returns:
            Accion a ejecutar
        """
        estado_actual = percepcion.datos

        # Verificar si ya alcanzamos el objetivo
        if self.verificar_objetivo(estado_actual):
            self.objetivo_alcanzado = True
            return Accion("objetivo_alcanzado", costo=0)

        # Si no hay plan o el plan se completó, crear uno nuevo
        if not self.plan_actual:
            self.planificar(estado_actual)

        # Ejecutar siguiente acción del plan
        if self.plan_actual:
            return self.plan_actual.pop(0)
        else:
            # No se pudo crear un plan
            return Accion("esperar", costo=0.1)

    def verificar_objetivo(self, estado: Any) -> bool:
        """
        Verifica si se alcanzó el objetivo.

        Args:
            estado: Estado actual a verificar

        Returns:
            True si se alcanzó el objetivo
        """
        return self.funcion_objetivo(estado)

    def planificar(self, estado_inicial: Any):
        """
        Crea un plan para alcanzar el objetivo desde el estado inicial.

        Este método debe ser implementado por subclases con algoritmos
        específicos de búsqueda (BFS, DFS, A*, etc.)

        Args:
            estado_inicial: Estado desde donde planificar
        """
        # Implementación básica - debe ser sobreescrita
        self.plan_actual = []

    def obtener_acciones_posibles(self, estado: Any) -> List[Accion]:
        """
        Obtiene las acciones posibles desde un estado dado.

        Debe ser implementado por subclases específicas del dominio.

        Args:
            estado: Estado desde donde obtener acciones

        Returns:
            Lista de acciones posibles
        """
        return []

    def aplicar_accion(self, estado: Any, accion: Accion) -> Any:
        """
        Simula el efecto de aplicar una acción en un estado.

        Debe ser implementado por subclases específicas del dominio.

        Args:
            estado: Estado actual
            accion: Acción a aplicar

        Returns:
            Nuevo estado resultante
        """
        return estado

    def busqueda_amplitud(self, estado_inicial: Any) -> List[Accion]:
        """
        Implementa búsqueda en amplitud (BFS) para encontrar un plan.

        BFS garantiza encontrar el camino más corto en grafos no ponderados.

        Args:
            estado_inicial: Estado desde donde iniciar la búsqueda

        Returns:
            Lista de acciones que llevan al objetivo
        """
        if self.verificar_objetivo(estado_inicial):
            return []

        # Cola para BFS: (estado, camino_acciones)
        cola = deque([(estado_inicial, [])])
        visitados = {self.estado_a_str(estado_inicial)}

        max_iteraciones = 10000
        iteracion = 0

        while cola and iteracion < max_iteraciones:
            iteracion += 1
            estado_actual, camino = cola.popleft()

            # Explorar acciones posibles
            for accion in self.obtener_acciones_posibles(estado_actual):
                nuevo_estado = self.aplicar_accion(estado_actual, accion)
                estado_str = self.estado_a_str(nuevo_estado)

                if estado_str not in visitados:
                    visitados.add(estado_str)
                    nuevo_camino = camino + [accion]

                    # Verificar si alcanzamos el objetivo
                    if self.verificar_objetivo(nuevo_estado):
                        return nuevo_camino

                    cola.append((nuevo_estado, nuevo_camino))

        # No se encontró camino
        return []

    def busqueda_profundidad(
        self,
        estado_inicial: Any,
        profundidad_maxima: int = 50
    ) -> List[Accion]:
        """
        Implementa búsqueda en profundidad limitada (DFS).

        Args:
            estado_inicial: Estado desde donde iniciar
            profundidad_maxima: Límite de profundidad

        Returns:
            Lista de acciones que llevan al objetivo
        """
        visitados = set()

        def dfs_recursivo(estado: Any, camino: List[Accion], profundidad: int) -> Optional[List[Accion]]:
            if profundidad > profundidad_maxima:
                return None

            if self.verificar_objetivo(estado):
                return camino

            estado_str = self.estado_a_str(estado)
            if estado_str in visitados:
                return None

            visitados.add(estado_str)

            for accion in self.obtener_acciones_posibles(estado):
                nuevo_estado = self.aplicar_accion(estado, accion)
                resultado = dfs_recursivo(nuevo_estado, camino + [accion], profundidad + 1)
                if resultado is not None:
                    return resultado

            return None

        return dfs_recursivo(estado_inicial, [], 0) or []

    def estado_a_str(self, estado: Any) -> str:
        """
        Convierte un estado a string para comparación.

        Args:
            estado: Estado a convertir

        Returns:
            Representación en string del estado
        """
        return str(estado)

    def __str__(self):
        return f"AgenteBasadoEnObjetivos[{self.nombre}] - Plan: {len(self.plan_actual)} acciones"
