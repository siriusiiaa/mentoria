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
import { StudentPerformance } from '../types';

interface Props {
  data: StudentPerformance[];
}

const StudentPerformanceChart: React.FC<Props> = ({ data }) => {
  const topStudents = [...data]
    .sort((a, b) => b.averageScore - a.averageScore)
    .slice(0, 10)
    .map(student => ({
      name: student.studentName.split(' ').slice(0, 2).join(' '),
      'Promedio': student.averageScore,
      'Completación (%)': student.completionRate,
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
        Top 10 Estudiantes por Rendimiento
      </h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={topStudents}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="Promedio" fill="#3b82f6" />
          <Bar dataKey="Completación (%)" fill="#10b981" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default StudentPerformanceChart;
