import React from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import { CourseAnalytics } from '../types';

interface Props {
  data: CourseAnalytics[];
}

const CourseAnalyticsChart: React.FC<Props> = ({ data }) => {
  const chartData = data.map(course => ({
    name: course.courseName.length > 20
      ? course.courseName.substring(0, 20) + '...'
      : course.courseName,
    'Inscritos': course.enrollmentCount,
    'Completación (%)': course.completionRate,
    'Abandono (%)': course.dropoutRate,
  }));

  return (
    <div style={{
      backgroundColor: 'white',
      borderRadius: '8px',
      padding: '20px',
      boxShadow: '0 1px 3px rgba(0,0,0,0.1)',
    }}>
      <h2 style={{
        fontSize: '18px',
        fontWeight: 'bold',
        color: '#1f2937',
        marginBottom: '20px',
      }}>
        Analíticas por Curso
      </h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="Inscritos" fill="#8b5cf6" />
          <Bar dataKey="Completación (%)" fill="#10b981" />
          <Bar dataKey="Abandono (%)" fill="#ef4444" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default CourseAnalyticsChart;
