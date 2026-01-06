import axios from 'axios';
import { Analytics } from '../types';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyticsApi = {
  getOverview: async (): Promise<Analytics> => {
    const response = await api.get('/analytics/overview');
    return response.data;
  },

  getStudentPerformance: async () => {
    const response = await api.get('/analytics/students/performance');
    return response.data;
  },

  getCourseAnalytics: async () => {
    const response = await api.get('/analytics/courses/analytics');
    return response.data;
  },

  getEngagementMetrics: async () => {
    const response = await api.get('/analytics/engagement');
    return response.data;
  },

  getPredictions: async () => {
    const response = await api.get('/analytics/predictions');
    return response.data;
  },

  regenerateData: async () => {
    const response = await api.post('/analytics/regenerate');
    return response.data;
  },
};

export default api;
