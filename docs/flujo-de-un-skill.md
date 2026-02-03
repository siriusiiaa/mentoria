# Flujo de Funcionamiento de un Skill

Este documento explica visualmente cómo funciona el flujo completo cuando Claude usa un Skill.

## Diagrama de Flujo

```
┌─────────────────────────────────────────────────────────────────┐
│                         USUARIO                                 │
│                                                                 │
│  "¿Cuál es la raíz cuadrada de 144?"                           │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 1. Mensaje del usuario
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                    TU APLICACIÓN                                │
│                                                                 │
│  • Recibe el mensaje                                           │
│  • Envía a la API de Claude con los Skills disponibles        │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 2. Request a API
                     │    + mensaje
                     │    + lista de tools
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                     API DE CLAUDE                               │
│                                                                 │
│  Claude analiza:                                               │
│  • ¿Necesito usar algún Skill?                                │
│  • Sí → Necesito "calculator" con operation="sqrt(144)"       │
│                                                                 │
│  Retorna: tool_use                                             │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 3. Response con tool_use
                     │    {
                     │      "type": "tool_use",
                     │      "name": "calculator",
                     │      "input": {"operation": "sqrt(144)"}
                     │    }
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                    TU APLICACIÓN                                │
│                                                                 │
│  • Detecta que Claude quiere usar un Skill                     │
│  • Extrae: name="calculator", input={"operation": "sqrt(144)"} │
│  • Ejecuta la función: calculator("sqrt(144)")                 │
│  • Obtiene resultado: {"result": 12.0}                         │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 4. Envía el resultado de vuelta
                     │    {
                     │      "type": "tool_result",
                     │      "content": '{"result": 12.0}'
                     │    }
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                     API DE CLAUDE                               │
│                                                                 │
│  Claude procesa el resultado:                                  │
│  • El resultado es 12.0                                        │
│  • Ahora puedo responder al usuario                            │
│                                                                 │
│  Retorna: mensaje final                                        │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 5. Response final
                     │    {
                     │      "type": "text",
                     │      "text": "La raíz cuadrada de 144 es 12"
                     │    }
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                    TU APLICACIÓN                                │
│                                                                 │
│  • Recibe la respuesta final                                   │
│  • La muestra al usuario                                       │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 6. Muestra respuesta
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                         USUARIO                                 │
│                                                                 │
│  Ve: "La raíz cuadrada de 144 es 12"                           │
└─────────────────────────────────────────────────────────────────┘
```

## Desglose Detallado

### Paso 1: Usuario envía mensaje
```python
user_message = "¿Cuál es la raíz cuadrada de 144?"
```

### Paso 2: Tu app envía a Claude
```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=[calculator_tool],  # ← Skills disponibles
    messages=[{"role": "user", "content": user_message}]
)
```

### Paso 3: Claude decide usar un Skill
```python
# Claude retorna algo como:
{
    "stop_reason": "tool_use",
    "content": [
        {
            "type": "tool_use",
            "id": "toolu_123",
            "name": "calculator",
            "input": {"operation": "sqrt(144)"}
        }
    ]
}
```

### Paso 4: Tu app ejecuta el Skill
```python
# Extraes la info del tool_use
tool_use = response.content[0]
tool_name = tool_use.name           # "calculator"
tool_input = tool_use.input         # {"operation": "sqrt(144)"}

# Ejecutas tu función
result = calculator(tool_input["operation"])
# result = {"result": 12.0}
```

### Paso 5: Envías el resultado de vuelta a Claude
```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=[calculator_tool],
    messages=[
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": response.content},  # El tool_use original
        {
            "role": "user",
            "content": [{
                "type": "tool_result",
                "tool_use_id": tool_use.id,
                "content": str(result)  # '{"result": 12.0}'
            }]
        }
    ]
)
```

### Paso 6: Claude responde al usuario
```python
# Claude retorna:
{
    "stop_reason": "end_turn",
    "content": [
        {
            "type": "text",
            "text": "La raíz cuadrada de 144 es 12"
        }
    ]
}
```

## Casos Especiales

### Claude usa múltiples Skills

Si una pregunta requiere varios Skills, el flujo se repite:

```
Usuario: "¿Cuál es la raíz de 144 más la raíz de 256?"
   ↓
Claude: tool_use → calculator("sqrt(144)")
   ↓
Tu app: resultado = 12
   ↓
Claude: tool_use → calculator("sqrt(256)")
   ↓
Tu app: resultado = 16
   ↓
Claude: "La suma es 28"
```

### Claude no necesita ningún Skill

A veces Claude puede responder directamente:

```
Usuario: "¿Cuánto es 2 + 2?"
   ↓
Claude: stop_reason="end_turn"
        "2 + 2 es igual a 4"
```

Claude solo usa Skills cuando realmente los necesita.

## Puntos Clave

1. **Bidireccional**: Es una conversación de ida y vuelta
2. **Claude decide**: Tú ofreces Skills, pero Claude decide cuándo usarlos
3. **Loop necesario**: Necesitas un bucle para manejar múltiples tool_use
4. **Estado compartido**: Los mensajes se acumulan para mantener contexto

## Código Completo del Loop

```python
def chat_with_tools(client, user_message, tools):
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )

        # Caso 1: Claude terminó
        if response.stop_reason == "end_turn":
            return response.content[0].text

        # Caso 2: Claude quiere usar un Skill
        if response.stop_reason == "tool_use":
            tool_use = next(b for b in response.content if b.type == "tool_use")

            # Ejecutar Skill
            result = execute_tool(tool_use.name, tool_use.input)

            # Añadir a mensajes
            messages.append({"role": "assistant", "content": response.content})
            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": str(result)
                }]
            })

            # Continuar el loop
            continue
```

Este loop maneja automáticamente:
- ✅ Múltiples llamadas a Skills
- ✅ Skills encadenados
- ✅ Errores en Skills (si retornas el error, Claude lo maneja)
- ✅ Conversaciones largas

## Próximos Pasos

Ahora que entiendes el flujo, puedes:
1. Experimentar con el [ejemplo básico](../examples/skills/calculator_skill.py)
2. Crear tus propios Skills personalizados
3. Combinar múltiples Skills en una aplicación
