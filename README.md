# MentorIA - Learning Analytics Platform

Plataforma completa de **Learning Analytics** (Analíticas del Aprendizaje) con datos sintéticos para simular y analizar procesos educativos.

## 🎯 Características

### Analíticas Implementadas

1. **Rendimiento de Estudiantes**
   - Calificaciones promedio
   - Tasas de completación de actividades
   - Horas de estudio totales
   - Tendencias de mejora/declive

2. **Analíticas de Cursos**
   - Tasas de inscripción y completación
   - Tasas de abandono
   - Tiempo promedio de completación
   - Puntuaciones de popularidad

3. **Métricas de Engagement**
   - Usuarios activos (diarios, semanales, mensuales)
   - Duración promedio de sesiones
   - Distribución de actividades por tipo
   - Patrones de uso temporal

4. **Predicción de Riesgo**
   - Probabilidad de abandono por estudiante
   - Factores de riesgo (engagement, rendimiento, consistencia)
   - Intervenciones recomendadas personalizadas
   - Clasificación de riesgo (bajo, medio, alto)

5. **Patrones de Aprendizaje**
   - Horarios preferidos de estudio
   - Tipos de actividad favoritos
   - Frecuencia de estudio
   - Horas pico de rendimiento

## 🏗️ Arquitectura

```
mentoria/
├── backend/              # API REST con Node.js + TypeScript
│   ├── src/
│   │   ├── controllers/  # Controladores de rutas
│   │   ├── models/       # Tipos y modelos de datos
│   │   ├── routes/       # Definición de rutas API
│   │   ├── services/     # Lógica de análisis
│   │   ├── utils/        # Generador de datos sintéticos
│   │   └── index.ts      # Punto de entrada
│   └── package.json
│
└── frontend/             # Dashboard con React + TypeScript
    ├── src/
    │   ├── components/   # Componentes reutilizables
    │   ├── pages/        # Páginas de la aplicación
    │   ├── services/     # Cliente API
    │   ├── types/        # Tipos TypeScript
    │   └── App.tsx       # Componente principal
    └── package.json
```

## 🚀 Inicio Rápido

### Prerrequisitos

- Node.js 18+
- npm o yarn

### Instalación y Ejecución

#### 1. Instalar dependencias del backend

```bash
cd backend
npm install
```

#### 2. Iniciar el servidor backend

```bash
npm run dev
```

El servidor estará disponible en `http://localhost:5000`

#### 3. En otra terminal, instalar dependencias del frontend

```bash
cd frontend
npm install
```

#### 4. Iniciar el frontend

```bash
npm run dev
```

El dashboard estará disponible en `http://localhost:3000`

## 📊 API Endpoints

### Analytics

- `GET /api/analytics/overview` - Todas las analíticas (completo)
- `GET /api/analytics/students/performance` - Rendimiento de estudiantes
- `GET /api/analytics/courses/analytics` - Analíticas de cursos
- `GET /api/analytics/engagement` - Métricas de engagement
- `GET /api/analytics/predictions` - Predicciones de riesgo
- `GET /api/analytics/students/:id/pattern` - Patrón de aprendizaje individual

### Datos

- `GET /api/analytics/students` - Lista de estudiantes
- `GET /api/analytics/courses` - Lista de cursos
- `GET /api/analytics/enrollments` - Inscripciones
- `POST /api/analytics/regenerate` - Regenerar datos sintéticos

### Health Check

- `GET /api/health` - Estado del servidor

## 🎨 Dashboard

El dashboard incluye:

- **Tarjetas de estadísticas**: Resumen de métricas clave
- **Gráfico de barras**: Top 10 estudiantes por rendimiento
- **Gráfico de cursos**: Analíticas comparativas de todos los cursos
- **Gráfico de líneas**: Usuarios activos diarios (últimos 30 días)
- **Gráfico circular**: Distribución de actividades por tipo
- **Tabla de riesgo**: Estudiantes con mayor probabilidad de abandono

## 💾 Datos Sintéticos

El generador crea datos realistas para:

- **50 estudiantes** con nombres en español
- **10 cursos** de diferentes categorías y niveles
- **Actividades** de 5 tipos: video, quiz, assignment, reading, discussion
- **Inscripciones** con estados: active, completed, dropped
- **Sesiones de estudio** con duración y frecuencia variables

Los datos se generan aleatoriamente pero con patrones realistas:
- Estudiantes con diferentes niveles de riesgo
- Distribución normal de calificaciones
- Patrones de engagement variables
- Tendencias de mejora/declive basadas en actividad

## 🔧 Tecnologías

### Backend
- Node.js
- Express
- TypeScript
- UUID para IDs únicos

### Frontend
- React 18
- TypeScript
- Vite (build tool)
- Recharts (visualizaciones)
- Axios (HTTP client)

## 📈 Flujo de Trabajo de Analytics

1. **Generación de Datos**: Los datos sintéticos se generan al inicio
2. **Procesamiento**: El servicio de analytics calcula métricas en tiempo real
3. **API REST**: Los endpoints exponen los datos procesados
4. **Visualización**: El frontend consume la API y muestra dashboards interactivos
5. **Actualización**: Los datos pueden regenerarse con un botón

## 🎯 Casos de Uso

- **Educadores**: Monitorear el progreso de estudiantes
- **Administradores**: Evaluar la efectividad de cursos
- **Investigadores**: Analizar patrones de aprendizaje
- **Desarrolladores**: Implementar sistemas de Learning Analytics
- **Estudiantes de IA**: Entrenamiento de modelos predictivos

## 🔮 Posibles Extensiones

- Base de datos persistente (PostgreSQL, MongoDB)
- Autenticación y autorización
- Machine Learning para predicciones más precisas
- Exportación de reportes (PDF, Excel)
- Notificaciones automáticas para intervenciones
- Dashboard para estudiantes individuales
- Comparación entre cohortes
- Análisis de sentimiento en discusiones
- Recomendaciones personalizadas de contenido

## 📝 Licencia

MIT

## 👨‍💻 Desarrollo

Para contribuir o modificar el proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature
3. Haz commit de tus cambios
4. Push a la rama
5. Abre un Pull Request

---

Desarrollado con ❤️ para mejorar la educación a través de datos
