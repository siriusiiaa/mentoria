import React from 'react';
import { PredictionData } from '../types';

interface Props {
  data: PredictionData[];
}

const RiskPredictionTable: React.FC<Props> = ({ data }) => {
  const highRiskStudents = [...data]
    .filter(student => student.dropoutProbability > 40)
    .sort((a, b) => b.dropoutProbability - a.dropoutProbability)
    .slice(0, 10);

  const getRiskColor = (probability: number) => {
    if (probability > 60) return '#ef4444';
    if (probability > 40) return '#f59e0b';
    return '#10b981';
  };

  const getRiskLabel = (probability: number) => {
    if (probability > 60) return 'Alto';
    if (probability > 40) return 'Medio';
    return 'Bajo';
  };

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
        Estudiantes en Riesgo de Abandono
      </h2>
      <div style={{ overflowX: 'auto' }}>
        <table style={{
          width: '100%',
          borderCollapse: 'collapse',
        }}>
          <thead>
            <tr style={{ borderBottom: '2px solid #e5e7eb' }}>
              <th style={{ padding: '12px', textAlign: 'left', fontSize: '14px', color: '#6b7280' }}>
                Estudiante
              </th>
              <th style={{ padding: '12px', textAlign: 'center', fontSize: '14px', color: '#6b7280' }}>
                Prob. Abandono
              </th>
              <th style={{ padding: '12px', textAlign: 'center', fontSize: '14px', color: '#6b7280' }}>
                Riesgo
              </th>
              <th style={{ padding: '12px', textAlign: 'left', fontSize: '14px', color: '#6b7280' }}>
                Intervenciones Recomendadas
              </th>
            </tr>
          </thead>
          <tbody>
            {highRiskStudents.map((student, index) => (
              <tr key={student.studentId} style={{
                borderBottom: '1px solid #e5e7eb',
                backgroundColor: index % 2 === 0 ? '#f9fafb' : 'white',
              }}>
                <td style={{ padding: '12px', fontSize: '14px' }}>
                  {student.studentName}
                </td>
                <td style={{ padding: '12px', textAlign: 'center', fontSize: '14px', fontWeight: 'bold' }}>
                  {student.dropoutProbability.toFixed(1)}%
                </td>
                <td style={{ padding: '12px', textAlign: 'center' }}>
                  <span style={{
                    padding: '4px 8px',
                    borderRadius: '4px',
                    fontSize: '12px',
                    fontWeight: 'bold',
                    backgroundColor: getRiskColor(student.dropoutProbability) + '20',
                    color: getRiskColor(student.dropoutProbability),
                  }}>
                    {getRiskLabel(student.dropoutProbability)}
                  </span>
                </td>
                <td style={{ padding: '12px', fontSize: '12px', color: '#6b7280' }}>
                  <ul style={{ margin: 0, paddingLeft: '20px' }}>
                    {student.recommendedInterventions.slice(0, 2).map((intervention, i) => (
                      <li key={i}>{intervention}</li>
                    ))}
                  </ul>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default RiskPredictionTable;
