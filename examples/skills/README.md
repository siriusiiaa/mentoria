# Ejemplo Básico: Cómo Crear un Skill de Claude

Este ejemplo muestra paso a paso cómo crear un Skill (herramienta) personalizado para Claude.

## Ejemplo: Calculadora Avanzada

Crearemos un Skill que permite a Claude realizar operaciones matemáticas complejas.

## Paso 1: Definir el Skill

Primero, definimos la estructura del Skill en formato JSON:

```json
{
  "name": "calculator",
  "description": "Realiza operaciones matemáticas avanzadas. Usa este tool cuando necesites calcular expresiones matemáticas complejas que involucren raíces, potencias, logaritmos, trigonometría, etc.",
  "input_schema": {
    "type": "object",
    "properties": {
      "operation": {
        "type": "string",
        "description": "La operación matemática a realizar. Ejemplos: 'sqrt(16)', 'pow(2,8)', 'sin(90)', 'log(100)'"
      }
    },
    "required": ["operation"]
  }
}
```

### Elementos clave:

- **name**: Identificador del Skill
- **description**: Explica a Claude cuándo y cómo usar el Skill
- **input_schema**: Define los parámetros usando JSON Schema
  - **type**: El tipo de datos (object, string, number, etc.)
  - **properties**: Los campos que acepta el Skill
  - **required**: Qué campos son obligatorios

## Paso 2: Implementar la Función

Ahora implementamos la lógica en Python:

```python
import math
import re

def calculator(operation: str) -> dict:
    """
    Ejecuta operaciones matemáticas avanzadas

    Args:
        operation: String con la operación a realizar

    Returns:
        Diccionario con el resultado o error
    """
    try:
        # Funciones matemáticas permitidas
        allowed_functions = {
            'sqrt': math.sqrt,
            'pow': math.pow,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log10,
            'ln': math.log,
            'abs': abs,
            'round': round
        }

        # Evaluamos la expresión de forma segura
        # Reemplazamos las funciones por sus equivalentes
        result = eval(operation, {"__builtins__": {}}, allowed_functions)

        return {
            "result": result,
            "operation": operation
        }
    except Exception as e:
        return {
            "error": str(e),
            "operation": operation
        }
```

### Puntos importantes:

1. **Validación**: Limitamos las funciones disponibles por seguridad
2. **Manejo de errores**: Capturamos excepciones y retornamos errores claros
3. **Retorno estructurado**: Devolvemos un diccionario con el resultado

## Paso 3: Integrar con Claude

Ahora conectamos el Skill con la API de Claude:

```python
import anthropic

# Inicializar cliente
client = anthropic.Anthropic(api_key="tu-api-key")

# Definir el Skill
tools = [
    {
        "name": "calculator",
        "description": "Realiza operaciones matemáticas avanzadas. Usa este tool cuando necesites calcular expresiones matemáticas complejas.",
        "input_schema": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "description": "La operación matemática a realizar"
                }
            },
            "required": ["operation"]
        }
    }
]

# Hacer una consulta
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=tools,
    messages=[
        {"role": "user", "content": "¿Cuánto es la raíz cuadrada de 144?"}
    ]
)
```

## Paso 4: Procesar las Llamadas al Skill

Cuando Claude decide usar el Skill, necesitamos procesar su llamada:

```python
def process_tool_call(tool_name: str, tool_input: dict) -> dict:
    """Procesa la llamada al Skill"""
    if tool_name == "calculator":
        return calculator(tool_input["operation"])
    else:
        return {"error": f"Skill desconocido: {tool_name}"}

# Loop de conversación completo
def chat_with_tools(user_message: str):
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )

        # Si Claude terminó, retornamos su respuesta
        if response.stop_reason == "end_turn":
            return response.content[0].text

        # Si Claude quiere usar un Skill
        if response.stop_reason == "tool_use":
            # Obtenemos la llamada al Skill
            tool_use = next(block for block in response.content if block.type == "tool_use")

            # Ejecutamos el Skill
            tool_result = process_tool_call(tool_use.name, tool_use.input)

            # Añadimos la respuesta del Skill a la conversación
            messages.append({"role": "assistant", "content": response.content})
            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": str(tool_result)
                }]
            })

            # Continuamos el loop para que Claude procese el resultado
            continue
```

## Paso 5: Usar el Sistema Completo

```python
# Ejemplo de uso
resultado = chat_with_tools("¿Cuánto es la raíz cuadrada de 144 más el logaritmo de 1000?")
print(resultado)
# Claude usará el Skill dos veces y responderá algo como:
# "La raíz cuadrada de 144 es 12, y el logaritmo base 10 de 1000 es 3.
#  Por lo tanto, 12 + 3 = 15"
```

## Flujo Completo

```
1. Usuario envía mensaje
     ↓
2. Claude analiza y decide usar "calculator"
     ↓
3. Claude retorna: tool_use con {operation: "sqrt(144)"}
     ↓
4. Tu código ejecuta calculator("sqrt(144)")
     ↓
5. Retornas: {result: 12.0, operation: "sqrt(144)"}
     ↓
6. Envías el resultado a Claude
     ↓
7. Claude procesa y responde al usuario: "La raíz cuadrada de 144 es 12"
```

## Ejecutar el Ejemplo

Revisa el archivo `calculator_skill.py` para ver la implementación completa lista para ejecutar.

```bash
# Instalar dependencias
pip install anthropic

# Configurar API key
export ANTHROPIC_API_KEY="tu-api-key"

# Ejecutar
python calculator_skill.py
```

## Conceptos Clave

1. **Definición clara**: La descripción del Skill es crucial para que Claude sepa cuándo usarlo
2. **Esquema estructurado**: Usa JSON Schema para definir parámetros
3. **Loop de conversación**: Necesitas un bucle para manejar múltiples llamadas a Skills
4. **Manejo de errores**: Siempre retorna información útil, incluso en errores
5. **Seguridad**: Valida y limita lo que los Skills pueden hacer

## Próximos Pasos

Una vez que domines este ejemplo básico, puedes crear Skills para:
- Consultar APIs externas
- Acceder a bases de datos
- Leer y escribir archivos
- Ejecutar comandos del sistema
- Integrar con servicios web

Revisa `calculator_skill.py` para ver el código completo y funcional.
