# 🚀 Guía de Inicio Rápido

## Instalación en 3 Pasos

### Paso 1: Clonar e instalar

```bash
# Si aún no has clonado el repo
git clone <tu-repo-url>
cd mentoria

# Instalar backend
cd backend
npm install

# En otra terminal, instalar frontend
cd frontend
npm install
```

### Paso 2: Iniciar el backend

```bash
cd backend
npm run dev
```

Verás:
```
🚀 Servidor ejecutándose en http://localhost:5000
📊 API de Analytics disponible en http://localhost:5000/api/analytics
```

### Paso 3: Iniciar el frontend

```bash
cd frontend
npm run dev
```

Abre tu navegador en `http://localhost:3000`

## 📝 Probar la API

### Verificar que el servidor está corriendo

```bash
curl http://localhost:5000/api/health
```

Respuesta:
```json
{
  "status": "ok",
  "message": "MentorIA Learning Analytics API is running"
}
```

### Obtener todas las analíticas

```bash
curl http://localhost:5000/api/analytics/overview | json_pp
```

### Ver rendimiento de estudiantes

```bash
curl http://localhost:5000/api/analytics/students/performance | json_pp
```

### Ver analíticas de cursos

```bash
curl http://localhost:5000/api/analytics/courses/analytics | json_pp
```

### Ver métricas de engagement

```bash
curl http://localhost:5000/api/analytics/engagement | json_pp
```

### Ver predicciones de riesgo

```bash
curl http://localhost:5000/api/analytics/predictions | json_pp
```

### Regenerar datos sintéticos

```bash
curl -X POST http://localhost:5000/api/analytics/regenerate
```

## 🎨 Explorar el Dashboard

Una vez que ambos servidores estén corriendo, visita `http://localhost:3000` para ver:

1. **Tarjetas de Resumen** - Estadísticas clave en la parte superior
2. **Gráfico de Rendimiento** - Top 10 estudiantes por calificación
3. **Gráfico de Cursos** - Comparación de todos los cursos
4. **Gráficos de Engagement** - Usuarios activos y distribución de actividades
5. **Tabla de Riesgo** - Estudiantes con mayor probabilidad de abandono

### Botón "Regenerar Datos"

Haz clic en el botón "🔄 Regenerar Datos" en la esquina superior derecha para crear un nuevo conjunto de datos sintéticos y ver cómo cambian las analíticas.

## 🔍 Estructura de Datos

### Estudiante

```typescript
{
  id: string
  name: string
  email: string
  enrollmentDate: Date
  cohort: string  // "2023-A", "2023-B", "2024-A", "2024-B"
  riskLevel: "low" | "medium" | "high"
}
```

### Curso

```typescript
{
  id: string
  name: string
  category: string
  difficulty: "beginner" | "intermediate" | "advanced"
  estimatedHours: number
}
```

### Rendimiento de Estudiante

```typescript
{
  studentId: string
  studentName: string
  averageScore: number
  completionRate: number
  totalHoursStudied: number
  coursesEnrolled: number
  coursesCompleted: number
  riskLevel: "low" | "medium" | "high"
  trend: "improving" | "stable" | "declining"
}
```

### Predicción de Riesgo

```typescript
{
  studentId: string
  studentName: string
  dropoutProbability: number  // 0-100
  recommendedInterventions: string[]
  factors: {
    engagementScore: number
    performanceScore: number
    consistencyScore: number
  }
}
```

## 🧪 Ejemplos de Uso

### Ejemplo 1: Identificar estudiantes en riesgo

```bash
curl http://localhost:5000/api/analytics/predictions | \
  jq '[.[] | select(.dropoutProbability > 60)]'
```

### Ejemplo 2: Cursos con mayor tasa de abandono

```bash
curl http://localhost:5000/api/analytics/courses/analytics | \
  jq 'sort_by(-.dropoutRate) | .[0:3]'
```

### Ejemplo 3: Estudiantes con mejor rendimiento

```bash
curl http://localhost:5000/api/analytics/students/performance | \
  jq 'sort_by(-.averageScore) | .[0:5]'
```

## 🐛 Solución de Problemas

### El backend no inicia

- Verifica que tienes Node.js 18+ instalado: `node --version`
- Asegúrate de estar en la carpeta `backend`
- Reinstala dependencias: `rm -rf node_modules && npm install`

### El frontend no se conecta al backend

- Verifica que el backend esté corriendo en el puerto 5000
- Revisa la consola del navegador para errores CORS
- El proxy de Vite debería manejar las llamadas a `/api`

### No veo datos en el dashboard

- Abre la consola del navegador (F12)
- Verifica que no haya errores de red
- Intenta hacer una llamada directa a `http://localhost:5000/api/analytics/overview`
- Haz clic en "Regenerar Datos" en el dashboard

## 📊 Métricas Disponibles

### Nivel de Estudiante
- Calificación promedio
- Tasa de completación
- Horas de estudio
- Tendencia de mejora
- Riesgo de abandono
- Patrones de aprendizaje

### Nivel de Curso
- Número de inscripciones
- Tasa de completación
- Tasa de abandono
- Tiempo promedio de finalización
- Puntuación de popularidad

### Nivel de Plataforma
- Usuarios activos (diario/semanal/mensual)
- Duración promedio de sesión
- Distribución de actividades
- Tendencias de engagement

## 🎯 Siguientes Pasos

1. Explora diferentes combinaciones de filtros en el dashboard
2. Prueba a regenerar los datos varias veces para ver diferentes escenarios
3. Examina el código fuente para entender los algoritmos
4. Extiende la plataforma con tus propias métricas
5. Integra con una base de datos real
6. Agrega autenticación y roles de usuario

## 💡 Tips

- Los datos se generan en memoria, por lo que se pierden al reiniciar el servidor
- Puedes ajustar el número de estudiantes y cursos en `dataGenerator.ts`
- Los algoritmos de predicción son simulados, pero siguen patrones realistas
- Usa el botón "Regenerar" para ver diferentes escenarios sin reiniciar

---

¿Tienes preguntas? Revisa el README.md principal para más detalles.
