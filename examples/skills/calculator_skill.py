#!/usr/bin/env python3
"""
Ejemplo básico de cómo crear un Skill (Tool) personalizado para Claude.

Este ejemplo implementa un Skill de calculadora que permite a Claude
realizar operaciones matemáticas avanzadas.
"""

import math
import os
from typing import Dict, Any
import anthropic


# =============================================================================
# PASO 1: Implementar la función del Skill
# =============================================================================

def calculator(operation: str) -> Dict[str, Any]:
    """
    Ejecuta operaciones matemáticas avanzadas.

    Este es el "backend" del Skill - el código que realmente hace el trabajo
    cuando Claude decide usar esta herramienta.

    Args:
        operation: String con la operación matemática a realizar
                  Ejemplos: "sqrt(144)", "pow(2, 8)", "sin(90)"

    Returns:
        Diccionario con el resultado o mensaje de error
    """
    try:
        # Definimos las funciones matemáticas permitidas por seguridad
        # Solo permitimos funciones matemáticas seguras
        allowed_functions = {
            'sqrt': math.sqrt,
            'pow': math.pow,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log10,
            'ln': math.log,
            'abs': abs,
            'round': round,
            'ceil': math.ceil,
            'floor': math.floor,
            'pi': math.pi,
            'e': math.e
        }

        # Evaluamos la expresión de forma controlada
        # NOTA: En producción, considera usar una librería más segura como numexpr
        result = eval(operation, {"__builtins__": {}}, allowed_functions)

        return {
            "success": True,
            "result": result,
            "operation": operation
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "operation": operation
        }


# =============================================================================
# PASO 2: Definir el Skill para Claude
# =============================================================================

# Esta es la definición del Skill que le enviamos a Claude
# Le dice a Claude qué hace el Skill, qué parámetros necesita, y cuándo usarlo
CALCULATOR_TOOL = {
    "name": "calculator",
    "description": (
        "Realiza operaciones matemáticas avanzadas incluyendo raíces cuadradas, "
        "potencias, logaritmos, funciones trigonométricas y más. "
        "Usa este tool cuando necesites calcular expresiones matemáticas que van "
        "más allá de aritmética básica."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "operation": {
                "type": "string",
                "description": (
                    "La operación matemática a realizar. "
                    "Ejemplos: 'sqrt(144)', 'pow(2, 8)', 'sin(90)', 'log(100)'. "
                    "Funciones disponibles: sqrt, pow, sin, cos, tan, log, ln, abs, round, ceil, floor. "
                    "Constantes disponibles: pi, e"
                )
            }
        },
        "required": ["operation"]
    }
}


# =============================================================================
# PASO 3: Procesar las llamadas a Skills
# =============================================================================

def process_tool_call(tool_name: str, tool_input: Dict[str, Any]) -> Dict[str, Any]:
    """
    Procesa las llamadas a Skills y ejecuta la función correspondiente.

    En una aplicación real con múltiples Skills, aquí tendrías un dispatcher
    que enruta a diferentes funciones según el tool_name.

    Args:
        tool_name: Nombre del Skill que Claude quiere usar
        tool_input: Parámetros que Claude envió para el Skill

    Returns:
        Resultado de ejecutar el Skill
    """
    if tool_name == "calculator":
        return calculator(tool_input["operation"])
    else:
        return {"error": f"Skill desconocido: {tool_name}"}


# =============================================================================
# PASO 4: Implementar el loop de conversación con Skills
# =============================================================================

def chat_with_tools(client: anthropic.Anthropic, user_message: str) -> str:
    """
    Maneja una conversación con Claude que puede incluir llamadas a Skills.

    Este es el "loop" principal que:
    1. Envía mensajes a Claude
    2. Detecta cuando Claude quiere usar un Skill
    3. Ejecuta el Skill
    4. Devuelve el resultado a Claude
    5. Repite hasta que Claude tenga una respuesta final

    Args:
        client: Cliente de Anthropic API
        user_message: Mensaje del usuario

    Returns:
        Respuesta final de Claude
    """
    messages = [{"role": "user", "content": user_message}]

    # Loop de conversación
    while True:
        # Hacemos la llamada a Claude con los Skills disponibles
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=[CALCULATOR_TOOL],  # Aquí pasamos los Skills disponibles
            messages=messages
        )

        print(f"[DEBUG] Stop reason: {response.stop_reason}")

        # Si Claude terminó de responder, retornamos su mensaje
        if response.stop_reason == "end_turn":
            # Buscamos el bloque de texto en la respuesta
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return "No se recibió respuesta de texto"

        # Si Claude quiere usar un Skill
        elif response.stop_reason == "tool_use":
            # Extraemos el bloque de tool_use
            tool_use_block = None
            for block in response.content:
                if block.type == "tool_use":
                    tool_use_block = block
                    break

            if not tool_use_block:
                return "Error: No se encontró tool_use en la respuesta"

            print(f"[DEBUG] Claude quiere usar: {tool_use_block.name}")
            print(f"[DEBUG] Con parámetros: {tool_use_block.input}")

            # Ejecutamos el Skill
            tool_result = process_tool_call(tool_use_block.name, tool_use_block.input)
            print(f"[DEBUG] Resultado del Skill: {tool_result}")

            # Añadimos la respuesta de Claude a los mensajes
            messages.append({
                "role": "assistant",
                "content": response.content
            })

            # Añadimos el resultado del Skill como un nuevo mensaje del usuario
            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": tool_use_block.id,
                    "content": str(tool_result)
                }]
            })

            # Continuamos el loop para que Claude procese el resultado
            continue

        else:
            return f"Stop reason inesperado: {response.stop_reason}"


# =============================================================================
# PASO 5: Función principal para probar el Skill
# =============================================================================

def main():
    """
    Función principal que demuestra el uso del Skill de calculadora.
    """
    # Obtener API key del entorno
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ Error: Define la variable de entorno ANTHROPIC_API_KEY")
        print("   export ANTHROPIC_API_KEY='tu-api-key'")
        return

    # Inicializar cliente
    client = anthropic.Anthropic(api_key=api_key)

    print("=" * 70)
    print("EJEMPLO: Skill de Calculadora para Claude")
    print("=" * 70)

    # Ejemplos de uso
    ejemplos = [
        "¿Cuánto es la raíz cuadrada de 144?",
        "Calcula 2 elevado a la 10",
        "¿Cuál es el seno de 90 grados?",
        "Dame el logaritmo de 1000",
        "¿Cuánto es la raíz cuadrada de 16 más el logaritmo de 100?"
    ]

    for i, pregunta in enumerate(ejemplos, 1):
        print(f"\n[Ejemplo {i}]")
        print(f"Usuario: {pregunta}")
        print("-" * 70)

        respuesta = chat_with_tools(client, pregunta)

        print(f"Claude: {respuesta}")
        print("=" * 70)


if __name__ == "__main__":
    main()
