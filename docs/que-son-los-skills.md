# ¿Qué son los Skills de Claude?

## Introducción

Los **Skills** (también conocidos como **Tools** o **Herramientas**) son funciones personalizadas que le permiten a Claude interactuar con sistemas externos, realizar acciones específicas o acceder a información adicional más allá de sus capacidades base.

## Concepto Básico

Un Skill es esencialmente una función que Claude puede "llamar" durante una conversación. Cuando defines un Skill:

1. **Le describes a Claude** qué hace la función (su propósito)
2. **Defines los parámetros** que necesita (entradas)
3. **Implementas la lógica** que se ejecutará cuando Claude use el Skill
4. **Claude decide** cuándo usar el Skill basándose en la conversación

## Componentes de un Skill

### 1. Nombre
Un identificador único para el Skill (ej: `get_weather`, `search_database`)

### 2. Descripción
Explica a Claude qué hace el Skill y cuándo debe usarlo

### 3. Esquema de Parámetros
Define qué información necesita el Skill (tipo de datos, si es requerido, etc.)

### 4. Función de Implementación
El código que realmente ejecuta la tarea cuando Claude llama al Skill

## Flujo de Uso

```
Usuario: "¿Qué temperatura hace en Madrid?"
    ↓
Claude analiza y decide usar el Skill "get_weather"
    ↓
Claude llama: get_weather(location: "Madrid")
    ↓
Tu código ejecuta la función y retorna: {"temperature": 22, "unit": "celsius"}
    ↓
Claude recibe el resultado y responde: "En Madrid hace 22°C"
```

## Ventajas

- ✅ **Extensibilidad**: Claude puede hacer cosas que no podría hacer solo
- ✅ **Datos en tiempo real**: Acceso a APIs, bases de datos, archivos
- ✅ **Acciones**: No solo responder, sino ejecutar comandos o cambios
- ✅ **Personalización**: Adaptas Claude a tus necesidades específicas

## Casos de Uso Comunes

1. **Consultar APIs externas** (clima, stocks, noticias)
2. **Acceder a bases de datos** (buscar usuarios, productos)
3. **Manipular archivos** (leer, escribir, buscar)
4. **Ejecutar cálculos complejos** (procesamiento de datos)
5. **Integrar con servicios** (enviar emails, crear tickets)

## Ejemplo Conceptual

Imagina que tienes una tienda online y quieres que Claude pueda consultar tu inventario:

```python
# Skill: check_inventory
{
  "name": "check_inventory",
  "description": "Consulta el stock disponible de un producto",
  "parameters": {
    "product_id": "ID del producto a consultar"
  }
}

# Cuando Claude lo usa:
# Usuario: "¿Tenemos stock de la camisa azul #123?"
# Claude llama: check_inventory(product_id="123")
# Tu función retorna: {"stock": 15, "warehouse": "A"}
# Claude responde: "Sí, tenemos 15 unidades en el almacén A"
```

## Siguiente Paso

Revisa el ejemplo práctico en `/examples/skills/` para ver cómo implementar un Skill real.
