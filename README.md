# MentorIA

Web de MentorIA - Recursos y ejemplos para aprender a trabajar con Claude

## 📚 Contenido

### Skills de Claude

Aprende a crear Skills (herramientas personalizadas) para Claude:

- **[¿Qué son los Skills?](docs/que-son-los-skills.md)** - Introducción conceptual a los Skills de Claude
- **[Ejemplo Básico](examples/skills/README.md)** - Tutorial paso a paso con una calculadora
- **[Código Completo](examples/skills/calculator_skill.py)** - Implementación funcional lista para usar
- **[Ejemplo Mínimo](examples/skills/ejemplo_minimo.py)** - El Skill más simple posible (solo 50 líneas)

## 🚀 Inicio Rápido

```bash
# Clonar el repositorio
git clone https://github.com/siriusiiaa/mentoria.git
cd mentoria

# Instalar dependencias para los ejemplos
pip install -r examples/skills/requirements.txt

# Configurar tu API key
export ANTHROPIC_API_KEY="tu-api-key-aqui"

# Ejecutar el ejemplo básico
python examples/skills/calculator_skill.py

# O el ejemplo mínimo
python examples/skills/ejemplo_minimo.py
```

## 📖 Guía de Aprendizaje

Si eres nuevo con Skills de Claude, sigue este orden:

1. Lee [¿Qué son los Skills?](docs/que-son-los-skills.md) para entender los conceptos
2. Revisa el [Ejemplo Mínimo](examples/skills/ejemplo_minimo.py) (50 líneas de código)
3. Estudia el [Tutorial Completo](examples/skills/README.md) paso a paso
4. Ejecuta y experimenta con [calculator_skill.py](examples/skills/calculator_skill.py)
5. Crea tu propio Skill personalizado

## 🛠️ Estructura del Proyecto

```
mentoria/
├── docs/                          # Documentación conceptual
│   └── que-son-los-skills.md     # Introducción a Skills
├── examples/                      # Ejemplos prácticos
│   └── skills/                   # Ejemplos de Skills
│       ├── README.md             # Tutorial paso a paso
│       ├── calculator_skill.py   # Ejemplo completo
│       ├── ejemplo_minimo.py     # Ejemplo mínimo
│       └── requirements.txt      # Dependencias
└── README.md                      # Este archivo
```

## 💡 Conceptos Clave

Un **Skill** (o Tool) es una función personalizada que permite a Claude:

- 🌐 Consultar APIs externas
- 💾 Acceder a bases de datos
- 📁 Manipular archivos
- 🔢 Realizar cálculos complejos
- 🔗 Integrar con servicios externos

## 📝 Ejemplo Rápido

```python
# 1. Define el Skill
tool = {
    "name": "get_weather",
    "description": "Obtiene el clima actual de una ciudad",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "Nombre de la ciudad"}
        },
        "required": ["city"]
    }
}

# 2. Implementa la función
def get_weather(city: str) -> dict:
    # Tu lógica aquí (API call, etc.)
    return {"temperature": 22, "condition": "sunny"}

# 3. Úsalo con Claude
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=[tool],
    messages=[{"role": "user", "content": "¿Qué tiempo hace en Madrid?"}]
)
```

## 🔗 Recursos Adicionales

- [Documentación oficial de Anthropic](https://docs.anthropic.com/claude/docs/tool-use)
- [API Reference](https://docs.anthropic.com/claude/reference/)
- [Cookbook de ejemplos](https://github.com/anthropics/anthropic-cookbook)

## 🤝 Contribuir

¿Tienes ideas para nuevos ejemplos o mejoras? Las contribuciones son bienvenidas.

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.
