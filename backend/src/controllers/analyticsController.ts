import { Request, Response } from 'express';
import { AnalyticsService } from '../services/analyticsService';
import { DataGenerator } from '../utils/dataGenerator';

let dataStore: ReturnType<DataGenerator['generateAll']> | null = null;
let analyticsService: AnalyticsService | null = null;

function initializeData() {
  if (!dataStore) {
    const generator = new DataGenerator(50, 10);
    dataStore = generator.generateAll();
    analyticsService = new AnalyticsService(
      dataStore.students,
      dataStore.courses,
      dataStore.activities,
      dataStore.enrollments,
      dataStore.studySessions
    );
  }
}

export const getOverview = (req: Request, res: Response) => {
  try {
    initializeData();
    const analytics = analyticsService!.generateFullAnalytics();
    res.json(analytics);
  } catch (error) {
    res.status(500).json({ error: 'Error al generar analíticas' });
  }
};

export const getStudentPerformance = (req: Request, res: Response) => {
  try {
    initializeData();
    const performance = analyticsService!.calculateStudentPerformance();
    res.json(performance);
  } catch (error) {
    res.status(500).json({ error: 'Error al calcular rendimiento de estudiantes' });
  }
};

export const getCourseAnalytics = (req: Request, res: Response) => {
  try {
    initializeData();
    const courseAnalytics = analyticsService!.calculateCourseAnalytics();
    res.json(courseAnalytics);
  } catch (error) {
    res.status(500).json({ error: 'Error al calcular analíticas de cursos' });
  }
};

export const getEngagementMetrics = (req: Request, res: Response) => {
  try {
    initializeData();
    const engagement = analyticsService!.calculateEngagementMetrics();
    res.json(engagement);
  } catch (error) {
    res.status(500).json({ error: 'Error al calcular métricas de engagement' });
  }
};

export const getPredictions = (req: Request, res: Response) => {
  try {
    initializeData();
    const predictions = analyticsService!.predictDropoutRisk();
    res.json(predictions);
  } catch (error) {
    res.status(500).json({ error: 'Error al generar predicciones' });
  }
};

export const getLearningPattern = (req: Request, res: Response) => {
  try {
    const { studentId } = req.params;
    initializeData();
    const pattern = analyticsService!.getLearningPatterns(studentId);
    res.json(pattern);
  } catch (error) {
    res.status(500).json({ error: 'Error al obtener patrones de aprendizaje' });
  }
};

export const getStudents = (req: Request, res: Response) => {
  try {
    initializeData();
    res.json(dataStore!.students);
  } catch (error) {
    res.status(500).json({ error: 'Error al obtener estudiantes' });
  }
};

export const getCourses = (req: Request, res: Response) => {
  try {
    initializeData();
    res.json(dataStore!.courses);
  } catch (error) {
    res.status(500).json({ error: 'Error al obtener cursos' });
  }
};

export const getEnrollments = (req: Request, res: Response) => {
  try {
    initializeData();
    res.json(dataStore!.enrollments);
  } catch (error) {
    res.status(500).json({ error: 'Error al obtener inscripciones' });
  }
};

export const regenerateData = (req: Request, res: Response) => {
  try {
    dataStore = null;
    analyticsService = null;
    initializeData();
    res.json({ message: 'Datos regenerados exitosamente' });
  } catch (error) {
    res.status(500).json({ error: 'Error al regenerar datos' });
  }
};
