export interface StudentPerformance {
  studentId: string;
  studentName: string;
  averageScore: number;
  completionRate: number;
  totalHoursStudied: number;
  coursesEnrolled: number;
  coursesCompleted: number;
  riskLevel: 'low' | 'medium' | 'high';
  trend: 'improving' | 'stable' | 'declining';
}

export interface CourseAnalytics {
  courseId: string;
  courseName: string;
  enrollmentCount: number;
  completionRate: number;
  averageScore: number;
  averageTimeToComplete: number;
  dropoutRate: number;
  popularityScore: number;
}

export interface EngagementMetrics {
  totalActiveStudents: number;
  averageSessionDuration: number;
  dailyActiveUsers: number[];
  weeklyActiveUsers: number;
  monthlyActiveUsers: number;
  activitiesByType: {
    [key: string]: number;
  };
}

export interface PredictionData {
  studentId: string;
  studentName: string;
  dropoutProbability: number;
  recommendedInterventions: string[];
  factors: {
    engagementScore: number;
    performanceScore: number;
    consistencyScore: number;
  };
}

export interface Analytics {
  studentPerformance: StudentPerformance[];
  courseAnalytics: CourseAnalytics[];
  engagementMetrics: EngagementMetrics;
  predictionData: PredictionData[];
}
