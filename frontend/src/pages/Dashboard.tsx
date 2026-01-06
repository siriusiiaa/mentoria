import React, { useEffect, useState } from 'react';
import { analyticsApi } from '../services/api';
import { Analytics } from '../types';
import StatsCard from '../components/StatsCard';
import StudentPerformanceChart from '../components/StudentPerformanceChart';
import CourseAnalyticsChart from '../components/CourseAnalyticsChart';
import EngagementChart from '../components/EngagementChart';
import RiskPredictionTable from '../components/RiskPredictionTable';

const Dashboard: React.FC = () => {
  const [analytics, setAnalytics] = useState<Analytics | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadAnalytics = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await analyticsApi.getOverview();
      setAnalytics(data);
    } catch (err) {
      setError('Error al cargar las analíticas. Asegúrate de que el servidor esté ejecutándose.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleRegenerate = async () => {
    try {
      await analyticsApi.regenerateData();
      await loadAnalytics();
    } catch (err) {
      console.error('Error al regenerar datos:', err);
    }
  };

  useEffect(() => {
    loadAnalytics();
  }, []);

  if (loading) {
    return (
      <div style={{
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        height: '100vh',
        fontSize: '18px',
        color: '#6b7280',
      }}>
        Cargando analíticas...
      </div>
    );
  }

  if (error) {
    return (
      <div style={{
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
        height: '100vh',
        gap: '20px',
      }}>
        <p style={{ fontSize: '18px', color: '#ef4444' }}>{error}</p>
        <button
          onClick={loadAnalytics}
          style={{
            padding: '10px 20px',
            backgroundColor: '#3b82f6',
            color: 'white',
            border: 'none',
            borderRadius: '6px',
            cursor: 'pointer',
            fontSize: '14px',
          }}
        >
          Reintentar
        </button>
      </div>
    );
  }

  if (!analytics) {
    return null;
  }

  const totalStudents = analytics.studentPerformance.length;
  const avgScore = analytics.studentPerformance.reduce((sum, s) => sum + s.averageScore, 0) / totalStudents;
  const avgCompletionRate = analytics.studentPerformance.reduce((sum, s) => sum + s.completionRate, 0) / totalStudents;
  const highRiskCount = analytics.predictionData.filter(p => p.dropoutProbability > 60).length;

  return (
    <div style={{
      minHeight: '100vh',
      backgroundColor: '#f3f4f6',
      padding: '20px',
    }}>
      <div style={{ maxWidth: '1400px', margin: '0 auto' }}>
        <div style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          marginBottom: '30px',
        }}>
          <div>
            <h1 style={{
              fontSize: '32px',
              fontWeight: 'bold',
              color: '#1f2937',
              margin: 0,
            }}>
              MentorIA - Learning Analytics
            </h1>
            <p style={{
              fontSize: '16px',
              color: '#6b7280',
              margin: '5px 0 0 0',
            }}>
              Dashboard de Analíticas del Aprendizaje
            </p>
          </div>
          <button
            onClick={handleRegenerate}
            style={{
              padding: '10px 20px',
              backgroundColor: '#3b82f6',
              color: 'white',
              border: 'none',
              borderRadius: '6px',
              cursor: 'pointer',
              fontSize: '14px',
              fontWeight: '500',
            }}
          >
            🔄 Regenerar Datos
          </button>
        </div>

        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))',
          gap: '20px',
          marginBottom: '30px',
        }}>
          <StatsCard
            title="Total de Estudiantes"
            value={totalStudents}
            subtitle="Activos en la plataforma"
            color="#3b82f6"
          />
          <StatsCard
            title="Promedio General"
            value={`${avgScore.toFixed(1)}%`}
            subtitle="Calificación promedio"
            color="#10b981"
          />
          <StatsCard
            title="Tasa de Completación"
            value={`${avgCompletionRate.toFixed(1)}%`}
            subtitle="Actividades completadas"
            color="#f59e0b"
          />
          <StatsCard
            title="Estudiantes en Riesgo"
            value={highRiskCount}
            subtitle="Riesgo alto de abandono"
            color="#ef4444"
          />
          <StatsCard
            title="Usuarios Activos (Mes)"
            value={analytics.engagementMetrics.monthlyActiveUsers}
            subtitle="Últimos 30 días"
            color="#8b5cf6"
          />
          <StatsCard
            title="Sesión Promedio"
            value={`${analytics.engagementMetrics.averageSessionDuration} min`}
            subtitle="Duración media"
            color="#06b6d4"
          />
        </div>

        <div style={{ display: 'grid', gap: '20px', marginBottom: '30px' }}>
          <StudentPerformanceChart data={analytics.studentPerformance} />
          <CourseAnalyticsChart data={analytics.courseAnalytics} />
        </div>

        <div style={{ marginBottom: '30px' }}>
          <EngagementChart data={analytics.engagementMetrics} />
        </div>

        <RiskPredictionTable data={analytics.predictionData} />
      </div>
    </div>
  );
};

export default Dashboard;
