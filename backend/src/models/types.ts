export interface Student {
  id: string;
  name: string;
  email: string;
  enrollmentDate: Date;
  cohort: string;
  riskLevel: 'low' | 'medium' | 'high';
}

export interface Course {
  id: string;
  name: string;
  category: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
  estimatedHours: number;
}

export interface Activity {
  id: string;
  studentId: string;
  courseId: string;
  type: 'video' | 'quiz' | 'assignment' | 'reading' | 'discussion';
  timestamp: Date;
  duration: number;
  completed: boolean;
  score?: number;
}

export interface Enrollment {
  id: string;
  studentId: string;
  courseId: string;
  enrollmentDate: Date;
  completionDate?: Date;
  progress: number;
  status: 'active' | 'completed' | 'dropped';
}

export interface StudySession {
  id: string;
  studentId: string;
  courseId: string;
  startTime: Date;
  endTime: Date;
  duration: number;
  activitiesCompleted: number;
}

export interface Analytics {
  studentPerformance: StudentPerformance[];
  courseAnalytics: CourseAnalytics[];
  engagementMetrics: EngagementMetrics;
  predictionData: PredictionData[];
}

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

export interface LearningPattern {
  studentId: string;
  preferredLearningTime: string;
  preferredActivityType: string;
  averageSessionLength: number;
  studyFrequency: number;
  peakPerformanceHour: number;
}
