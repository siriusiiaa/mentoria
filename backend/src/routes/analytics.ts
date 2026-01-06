import { Router } from 'express';
import * as analyticsController from '../controllers/analyticsController';

const router = Router();

router.get('/overview', analyticsController.getOverview);
router.get('/students/performance', analyticsController.getStudentPerformance);
router.get('/courses/analytics', analyticsController.getCourseAnalytics);
router.get('/engagement', analyticsController.getEngagementMetrics);
router.get('/predictions', analyticsController.getPredictions);
router.get('/students/:studentId/pattern', analyticsController.getLearningPattern);
router.get('/students', analyticsController.getStudents);
router.get('/courses', analyticsController.getCourses);
router.get('/enrollments', analyticsController.getEnrollments);
router.post('/regenerate', analyticsController.regenerateData);

export default router;
