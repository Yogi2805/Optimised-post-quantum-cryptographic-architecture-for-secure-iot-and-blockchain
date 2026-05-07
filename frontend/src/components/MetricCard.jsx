import React from 'react';

export default function MetricCard({ label, value, sub, variant = 'default', icon }) {
  return (
    <div className={`metric-card ${variant}`}>
      <div className="metric-label">
        {icon && <span style={{ marginRight: 5 }}>{icon}</span>}
        {label}
      </div>
      <div className={`metric-value ${variant === 'default' ? 'gradient' : ''}`}>
        {value}
      </div>
      {sub && <div className="metric-sub">{sub}</div>}
    </div>
  );
}
