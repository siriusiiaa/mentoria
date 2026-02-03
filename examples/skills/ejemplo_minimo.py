#!/usr/bin/env python3
"""
EJEMPLO MÍNIMO: El Skill más simple posible

Este es el ejemplo más básico para entender los Skills de Claude.
Implementa un Skill que simplemente retorna la hora actual.
"""

import anthropic
from datetime import datetime

# 1️⃣ IMPLEMENTA LA FUNCIÓN
def get_current_time() -> dict:
    """Retorna la hora actual"""
    now = datetime.now()
    return {
        "time": now.strftime("%H:%M:%S"),
        "date": now.strftime("%Y-%m-%d")
    }


# 2️⃣ DEFINE EL SKILL
tool = {
    "name": "get_current_time",
    "description": "Obtiene la hora y fecha actual del sistema",
    "input_schema": {
        "type": "object",
        "properties": {}  # Este Skill no necesita parámetros
    }
}


# 3️⃣ USA EL SKILL CON CLAUDE
def ejemplo():
    client = anthropic.Anthropic()

    # Primera llamada: Claude decide si necesita el Skill
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        tools=[tool],
        messages=[{"role": "user", "content": "¿Qué hora es?"}]
    )

    # Si Claude quiere usar el Skill
    if response.stop_reason == "tool_use":
        # Extraer el tool_use
        tool_use = next(b for b in response.content if b.type == "tool_use")

        # Ejecutar el Skill
        result = get_current_time()

        # Segunda llamada: Dar el resultado a Claude
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=[tool],
            messages=[
                {"role": "user", "content": "¿Qué hora es?"},
                {"role": "assistant", "content": response.content},
                {
                    "role": "user",
                    "content": [{
                        "type": "tool_result",
                        "tool_use_id": tool_use.id,
                        "content": str(result)
                    }]
                }
            ]
        )

    # Mostrar respuesta final
    final_text = next(b.text for b in response.content if hasattr(b, "text"))
    print(f"Claude: {final_text}")


if __name__ == "__main__":
    ejemplo()
