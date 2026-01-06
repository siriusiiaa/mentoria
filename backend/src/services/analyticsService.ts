import {
  Student,
  Course,
  Activity,
  Enrollment,
  StudySession,
  StudentPerformance,
  CourseAnalytics,
  EngagementMetrics,
  PredictionData,
  LearningPattern,
  Analytics,
} from '../models/types';

export class AnalyticsService {
  constructor(
    private students: Student[],
    private courses: Course[],
    private activities: Activity[],
    private enrollments: Enrollment[],
    private studySessions: StudySession[]
  ) {}

  generateFullAnalytics(): Analytics {
    return {
      studentPerformance: this.calculateStudentPerformance(),
      courseAnalytics: this.calculateCourseAnalytics(),
      engagementMetrics: this.calculateEngagementMetrics(),
      predictionData: this.predictDropoutRisk(),
    };
  }

  calculateStudentPerformance(): StudentPerformance[] {
    return this.students.map(student => {
      const studentActivities = this.activities.filter(a => a.studentId === student.id);
      const studentEnrollments = this.enrollments.filter(e => e.studentId === student.id);
      const studentSessions = this.studySessions.filter(s => s.studentId === student.id);

      const scoredActivities = studentActivities.filter(a => a.score !== undefined);
      const averageScore = scoredActivities.length > 0
        ? scoredActivities.reduce((sum, a) => sum + (a.score || 0), 0) / scoredActivities.length
        : 0;

      const completedActivities = studentActivities.filter(a => a.completed).length;
      const completionRate = studentActivities.length > 0
        ? (completedActivities / studentActivities.length) * 100
        : 0;

      const totalHoursStudied = studentSessions.reduce((sum, s) => sum + s.duration, 0) / 60;

      const coursesCompleted = studentEnrollments.filter(e => e.status === 'completed').length;

      const trend = this.calculateTrend(student.id);

      return {
        studentId: student.id,
        studentName: student.name,
        averageScore: Math.round(averageScore * 100) / 100,
        completionRate: Math.round(completionRate * 100) / 100,
        totalHoursStudied: Math.round(totalHoursStudied * 100) / 100,
        coursesEnrolled: studentEnrollments.length,
        coursesCompleted,
        riskLevel: student.riskLevel,
        trend,
      };
    });
  }

  calculateCourseAnalytics(): CourseAnalytics[] {
    return this.courses.map(course => {
      const courseEnrollments = this.enrollments.filter(e => e.courseId === course.id);
      const enrollmentCount = courseEnrollments.length;

      const completedEnrollments = courseEnrollments.filter(e => e.status === 'completed');
      const completionRate = enrollmentCount > 0
        ? (completedEnrollments.length / enrollmentCount) * 100
        : 0;

      const droppedEnrollments = courseEnrollments.filter(e => e.status === 'dropped');
      const dropoutRate = enrollmentCount > 0
        ? (droppedEnrollments.length / enrollmentCount) * 100
        : 0;

      const courseActivities = this.activities.filter(a => a.courseId === course.id);
      const scoredActivities = courseActivities.filter(a => a.score !== undefined);
      const averageScore = scoredActivities.length > 0
        ? scoredActivities.reduce((sum, a) => sum + (a.score || 0), 0) / scoredActivities.length
        : 0;

      const completedWithTime = completedEnrollments.filter(e => e.completionDate);
      const averageTimeToComplete = completedWithTime.length > 0
        ? completedWithTime.reduce((sum, e) => {
            const days = (e.completionDate!.getTime() - e.enrollmentDate.getTime()) / (1000 * 60 * 60 * 24);
            return sum + days;
          }, 0) / completedWithTime.length
        : 0;

      const popularityScore = enrollmentCount * (completionRate / 100) * (1 - dropoutRate / 100);

      return {
        courseId: course.id,
        courseName: course.name,
        enrollmentCount,
        completionRate: Math.round(completionRate * 100) / 100,
        averageScore: Math.round(averageScore * 100) / 100,
        averageTimeToComplete: Math.round(averageTimeToComplete),
        dropoutRate: Math.round(dropoutRate * 100) / 100,
        popularityScore: Math.round(popularityScore * 100) / 100,
      };
    });
  }

  calculateEngagementMetrics(): EngagementMetrics {
    const now = new Date();
    const oneDayAgo = new Date(now.getTime() - 24 * 60 * 60 * 1000);
    const oneWeekAgo = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000);
    const oneMonthAgo = new Date(now.getTime() - 30 * 24 * 60 * 60 * 1000);

    const recentSessions = this.studySessions.filter(s => s.endTime >= oneMonthAgo);
    const activeStudentIds = new Set(recentSessions.map(s => s.studentId));
    const totalActiveStudents = activeStudentIds.size;

    const averageSessionDuration = recentSessions.length > 0
      ? recentSessions.reduce((sum, s) => sum + s.duration, 0) / recentSessions.length
      : 0;

    const dailyActiveStudents = new Set(
      this.studySessions.filter(s => s.endTime >= oneDayAgo).map(s => s.studentId)
    );

    const weeklyActiveStudents = new Set(
      this.studySessions.filter(s => s.endTime >= oneWeekAgo).map(s => s.studentId)
    );

    const monthlyActiveStudents = new Set(
      this.studySessions.filter(s => s.endTime >= oneMonthAgo).map(s => s.studentId)
    );

    const last30Days = Array.from({ length: 30 }, (_, i) => {
      const date = new Date(now);
      date.setDate(date.getDate() - i);
      date.setHours(0, 0, 0, 0);
      const nextDate = new Date(date);
      nextDate.setDate(nextDate.getDate() + 1);

      const dayStudents = new Set(
        this.studySessions
          .filter(s => s.endTime >= date && s.endTime < nextDate)
          .map(s => s.studentId)
      );

      return dayStudents.size;
    }).reverse();

    const activitiesByType = this.activities.reduce((acc, activity) => {
      acc[activity.type] = (acc[activity.type] || 0) + 1;
      return acc;
    }, {} as { [key: string]: number });

    return {
      totalActiveStudents,
      averageSessionDuration: Math.round(averageSessionDuration),
      dailyActiveUsers: last30Days,
      weeklyActiveUsers: weeklyActiveStudents.size,
      monthlyActiveUsers: monthlyActiveStudents.size,
      activitiesByType,
    };
  }

  predictDropoutRisk(): PredictionData[] {
    return this.students.map(student => {
      const studentActivities = this.activities.filter(a => a.studentId === student.id);
      const studentEnrollments = this.enrollments.filter(e => e.studentId === student.id);
      const studentSessions = this.studySessions.filter(s => s.studentId === student.id);

      const engagementScore = this.calculateEngagementScore(student.id);
      const performanceScore = this.calculatePerformanceScore(student.id);
      const consistencyScore = this.calculateConsistencyScore(student.id);

      const dropoutProbability = this.calculateDropoutProbability(
        engagementScore,
        performanceScore,
        consistencyScore,
        student.riskLevel
      );

      const recommendedInterventions = this.generateInterventions(
        dropoutProbability,
        engagementScore,
        performanceScore,
        consistencyScore
      );

      return {
        studentId: student.id,
        studentName: student.name,
        dropoutProbability: Math.round(dropoutProbability * 100) / 100,
        recommendedInterventions,
        factors: {
          engagementScore: Math.round(engagementScore * 100) / 100,
          performanceScore: Math.round(performanceScore * 100) / 100,
          consistencyScore: Math.round(consistencyScore * 100) / 100,
        },
      };
    });
  }

  getLearningPatterns(studentId: string): LearningPattern {
    const sessions = this.studySessions.filter(s => s.studentId === studentId);
    const activities = this.activities.filter(a => a.studentId === studentId);

    const hourCounts = new Array(24).fill(0);
    sessions.forEach(session => {
      const hour = session.startTime.getHours();
      hourCounts[hour]++;
    });
    const peakPerformanceHour = hourCounts.indexOf(Math.max(...hourCounts));

    const morningCount = sessions.filter(s => {
      const hour = s.startTime.getHours();
      return hour >= 6 && hour < 12;
    }).length;

    const afternoonCount = sessions.filter(s => {
      const hour = s.startTime.getHours();
      return hour >= 12 && hour < 18;
    }).length;

    const nightCount = sessions.filter(s => {
      const hour = s.startTime.getHours();
      return hour >= 18 || hour < 6;
    }).length;

    const preferredLearningTime =
      morningCount > afternoonCount && morningCount > nightCount ? 'morning' :
      afternoonCount > nightCount ? 'afternoon' : 'night';

    const activityCounts = activities.reduce((acc, a) => {
      acc[a.type] = (acc[a.type] || 0) + 1;
      return acc;
    }, {} as { [key: string]: number });

    const preferredActivityType = Object.entries(activityCounts)
      .sort(([, a], [, b]) => b - a)[0]?.[0] || 'video';

    const averageSessionLength = sessions.length > 0
      ? sessions.reduce((sum, s) => sum + s.duration, 0) / sessions.length
      : 0;

    const daysSinceEnrollment = (new Date().getTime() - this.students.find(s => s.id === studentId)!.enrollmentDate.getTime()) / (1000 * 60 * 60 * 24);
    const studyFrequency = daysSinceEnrollment > 0 ? sessions.length / daysSinceEnrollment : 0;

    return {
      studentId,
      preferredLearningTime,
      preferredActivityType,
      averageSessionLength: Math.round(averageSessionLength),
      studyFrequency: Math.round(studyFrequency * 100) / 100,
      peakPerformanceHour,
    };
  }

  private calculateEngagementScore(studentId: string): number {
    const sessions = this.studySessions.filter(s => s.studentId === studentId);
    const activities = this.activities.filter(a => a.studentId === studentId);

    const totalHours = sessions.reduce((sum, s) => sum + s.duration, 0) / 60;
    const completedActivities = activities.filter(a => a.completed).length;

    const engagementScore = Math.min(100, (totalHours / 10) * 30 + (completedActivities / 50) * 70);
    return engagementScore;
  }

  private calculatePerformanceScore(studentId: string): number {
    const activities = this.activities.filter(a => a.studentId === student.id && a.score !== undefined);

    if (activities.length === 0) return 50;

    const averageScore = activities.reduce((sum, a) => sum + (a.score || 0), 0) / activities.length;
    return averageScore;
  }

  private calculateConsistencyScore(studentId: string): number {
    const sessions = this.studySessions.filter(s => s.studentId === studentId);

    if (sessions.length < 2) return 50;

    sessions.sort((a, b) => a.startTime.getTime() - b.startTime.getTime());

    const gaps = [];
    for (let i = 1; i < sessions.length; i++) {
      const gapDays = (sessions[i].startTime.getTime() - sessions[i - 1].endTime.getTime()) / (1000 * 60 * 60 * 24);
      gaps.push(gapDays);
    }

    const averageGap = gaps.reduce((sum, g) => sum + g, 0) / gaps.length;
    const consistencyScore = Math.max(0, 100 - averageGap * 10);

    return consistencyScore;
  }

  private calculateDropoutProbability(
    engagement: number,
    performance: number,
    consistency: number,
    riskLevel: string
  ): number {
    const baseScore = (engagement * 0.4 + performance * 0.3 + consistency * 0.3);
    const riskMultiplier = riskLevel === 'high' ? 1.5 : riskLevel === 'medium' ? 1.2 : 1.0;

    const dropoutProb = Math.max(0, Math.min(100, (100 - baseScore) * riskMultiplier));
    return dropoutProb;
  }

  private calculateTrend(studentId: string): 'improving' | 'stable' | 'declining' {
    const activities = this.activities
      .filter(a => a.studentId === studentId && a.score !== undefined)
      .sort((a, b) => a.timestamp.getTime() - b.timestamp.getTime());

    if (activities.length < 5) return 'stable';

    const mid = Math.floor(activities.length / 2);
    const firstHalf = activities.slice(0, mid);
    const secondHalf = activities.slice(mid);

    const firstAvg = firstHalf.reduce((sum, a) => sum + (a.score || 0), 0) / firstHalf.length;
    const secondAvg = secondHalf.reduce((sum, a) => sum + (a.score || 0), 0) / secondHalf.length;

    const diff = secondAvg - firstAvg;

    if (diff > 5) return 'improving';
    if (diff < -5) return 'declining';
    return 'stable';
  }

  private generateInterventions(
    dropoutProb: number,
    engagement: number,
    performance: number,
    consistency: number
  ): string[] {
    const interventions: string[] = [];

    if (dropoutProb > 60) {
      interventions.push('Contacto inmediato con tutor académico');
      interventions.push('Sesión de mentoría personalizada');
    }

    if (engagement < 40) {
      interventions.push('Estrategias de motivación y engagement');
      interventions.push('Revisar contenido del curso para mayor interactividad');
    }

    if (performance < 60) {
      interventions.push('Refuerzo académico en temas débiles');
      interventions.push('Recursos de apoyo adicionales');
    }

    if (consistency < 50) {
      interventions.push('Establecer calendario de estudio regular');
      interventions.push('Recordatorios y notificaciones personalizadas');
    }

    if (interventions.length === 0) {
      interventions.push('Continuar monitoreando progreso');
    }

    return interventions;
  }
}
