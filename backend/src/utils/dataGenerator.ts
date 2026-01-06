import { v4 as uuidv4 } from 'uuid';
import {
  Student,
  Course,
  Activity,
  Enrollment,
  StudySession,
} from '../models/types';

const firstNames = [
  'María', 'Juan', 'Ana', 'Carlos', 'Laura', 'Miguel', 'Sofia', 'Diego',
  'Valentina', 'Andrés', 'Camila', 'Luis', 'Isabella', 'Jorge', 'Daniela',
  'Pedro', 'Gabriela', 'Roberto', 'Carolina', 'Fernando'
];

const lastNames = [
  'García', 'Rodríguez', 'Martínez', 'López', 'González', 'Pérez', 'Sánchez',
  'Ramírez', 'Torres', 'Flores', 'Rivera', 'Gómez', 'Díaz', 'Cruz', 'Morales',
  'Reyes', 'Jiménez', 'Hernández', 'Ruiz', 'Vargas'
];

const courseTemplates = [
  { name: 'Introducción a Python', category: 'Programación', difficulty: 'beginner' as const, estimatedHours: 40 },
  { name: 'Desarrollo Web Full Stack', category: 'Desarrollo Web', difficulty: 'intermediate' as const, estimatedHours: 80 },
  { name: 'Machine Learning Avanzado', category: 'IA', difficulty: 'advanced' as const, estimatedHours: 100 },
  { name: 'Bases de Datos SQL', category: 'Bases de Datos', difficulty: 'beginner' as const, estimatedHours: 35 },
  { name: 'React y TypeScript', category: 'Desarrollo Web', difficulty: 'intermediate' as const, estimatedHours: 60 },
  { name: 'Data Science con Python', category: 'Ciencia de Datos', difficulty: 'intermediate' as const, estimatedHours: 70 },
  { name: 'DevOps y CI/CD', category: 'DevOps', difficulty: 'advanced' as const, estimatedHours: 55 },
  { name: 'Seguridad en Aplicaciones Web', category: 'Seguridad', difficulty: 'advanced' as const, estimatedHours: 45 },
  { name: 'JavaScript Moderno', category: 'Programación', difficulty: 'beginner' as const, estimatedHours: 50 },
  { name: 'Análisis de Datos', category: 'Ciencia de Datos', difficulty: 'beginner' as const, estimatedHours: 40 }
];

const activityTypes = ['video', 'quiz', 'assignment', 'reading', 'discussion'] as const;

export class DataGenerator {
  private students: Student[] = [];
  private courses: Course[] = [];
  private activities: Activity[] = [];
  private enrollments: Enrollment[] = [];
  private studySessions: StudySession[] = [];

  constructor(
    private studentCount: number = 50,
    private courseCount: number = 10
  ) {}

  generateAll() {
    this.generateCourses();
    this.generateStudents();
    this.generateEnrollments();
    this.generateActivities();
    this.generateStudySessions();

    return {
      students: this.students,
      courses: this.courses,
      activities: this.activities,
      enrollments: this.enrollments,
      studySessions: this.studySessions,
    };
  }

  private generateStudents() {
    const cohorts = ['2023-A', '2023-B', '2024-A', '2024-B'];
    const riskLevels: Array<'low' | 'medium' | 'high'> = ['low', 'low', 'low', 'medium', 'high'];

    for (let i = 0; i < this.studentCount; i++) {
      const firstName = this.randomElement(firstNames);
      const lastName = this.randomElement(lastNames);
      const enrollmentDate = this.randomDate(new Date('2023-01-01'), new Date('2024-06-01'));

      this.students.push({
        id: uuidv4(),
        name: `${firstName} ${lastName}`,
        email: `${firstName.toLowerCase()}.${lastName.toLowerCase()}${i}@example.com`,
        enrollmentDate,
        cohort: this.randomElement(cohorts),
        riskLevel: this.randomElement(riskLevels),
      });
    }
  }

  private generateCourses() {
    this.courses = courseTemplates.map(template => ({
      id: uuidv4(),
      ...template,
    }));
  }

  private generateEnrollments() {
    for (const student of this.students) {
      const numEnrollments = this.randomInt(2, 6);
      const selectedCourses = this.shuffleArray([...this.courses])
        .slice(0, numEnrollments);

      for (const course of selectedCourses) {
        const enrollmentDate = new Date(student.enrollmentDate);
        enrollmentDate.setDate(enrollmentDate.getDate() + this.randomInt(0, 90));

        const status = this.randomWeighted(
          ['active', 'completed', 'dropped'],
          [0.5, 0.4, 0.1]
        ) as 'active' | 'completed' | 'dropped';

        const progress = status === 'completed' ? 100 :
                        status === 'dropped' ? this.randomInt(10, 60) :
                        this.randomInt(20, 95);

        let completionDate: Date | undefined;
        if (status === 'completed') {
          completionDate = new Date(enrollmentDate);
          completionDate.setDate(completionDate.getDate() + this.randomInt(30, 120));
        }

        this.enrollments.push({
          id: uuidv4(),
          studentId: student.id,
          courseId: course.id,
          enrollmentDate,
          completionDate,
          progress,
          status,
        });
      }
    }
  }

  private generateActivities() {
    for (const enrollment of this.enrollments) {
      const activitiesPerCourse = this.randomInt(10, 50);
      const startDate = new Date(enrollment.enrollmentDate);
      let currentDate = new Date(startDate);

      for (let i = 0; i < activitiesPerCourse; i++) {
        currentDate = new Date(currentDate);
        currentDate.setHours(currentDate.getHours() + this.randomInt(1, 48));

        const type = this.randomElement(activityTypes);
        const duration = this.randomInt(5, 120);
        const completed = Math.random() > 0.15;

        let score: number | undefined;
        if (type === 'quiz' || type === 'assignment') {
          score = completed ? this.randomInt(60, 100) : 0;
        }

        this.activities.push({
          id: uuidv4(),
          studentId: enrollment.studentId,
          courseId: enrollment.courseId,
          type,
          timestamp: new Date(currentDate),
          duration,
          completed,
          score,
        });
      }
    }
  }

  private generateStudySessions() {
    const sessionsPerStudent = this.randomInt(20, 100);

    for (const student of this.students) {
      const studentEnrollments = this.enrollments.filter(e => e.studentId === student.id);

      for (let i = 0; i < sessionsPerStudent; i++) {
        if (studentEnrollments.length === 0) continue;

        const enrollment = this.randomElement(studentEnrollments);
        const startTime = this.randomDate(
          new Date(enrollment.enrollmentDate),
          enrollment.completionDate || new Date()
        );

        const duration = this.randomInt(15, 180);
        const endTime = new Date(startTime);
        endTime.setMinutes(endTime.getMinutes() + duration);

        const activitiesCompleted = this.randomInt(1, 8);

        this.studySessions.push({
          id: uuidv4(),
          studentId: student.id,
          courseId: enrollment.courseId,
          startTime,
          endTime,
          duration,
          activitiesCompleted,
        });
      }
    }
  }

  private randomElement<T>(array: T[]): T {
    return array[Math.floor(Math.random() * array.length)];
  }

  private randomInt(min: number, max: number): number {
    return Math.floor(Math.random() * (max - min + 1)) + min;
  }

  private randomDate(start: Date, end: Date): Date {
    return new Date(start.getTime() + Math.random() * (end.getTime() - start.getTime()));
  }

  private shuffleArray<T>(array: T[]): T[] {
    const shuffled = [...array];
    for (let i = shuffled.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
  }

  private randomWeighted(items: string[], weights: number[]): string {
    const totalWeight = weights.reduce((sum, w) => sum + w, 0);
    let random = Math.random() * totalWeight;

    for (let i = 0; i < items.length; i++) {
      random -= weights[i];
      if (random <= 0) {
        return items[i];
      }
    }
    return items[items.length - 1];
  }
}
