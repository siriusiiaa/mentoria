import React from 'react';

interface StatsCardProps {
  title: string;
  value: string | number;
  subtitle?: string;
  color?: string;
}

const StatsCard: React.FC<StatsCardProps> = ({ title, value, subtitle, color = '#3b82f6' }) => {
  return (
    <div style={{
      backgroundColor: 'white',
      borderRadius: '8px',
      padding: '20px',
      boxShadow: '0 1px 3px rgba(0,0,0,0.1)',
      borderLeft: `4px solid ${color}`,
    }}>
      <h3 style={{
        fontSize: '14px',
        color: '#6b7280',
        margin: '0 0 8px 0',
        fontWeight: '500',
      }}>
        {title}
      </h3>
      <p style={{
        fontSize: '28px',
        fontWeight: 'bold',
        color: '#1f2937',
        margin: '0 0 4px 0',
      }}>
        {value}
      </p>
      {subtitle && (
        <p style={{
          fontSize: '12px',
          color: '#9ca3af',
          margin: 0,
        }}>
          {subtitle}
        </p>
      )}
    </div>
  );
};

export default StatsCard;
