import React from 'react';

const NAV_ITEMS = [
  { id: 'dashboard',    icon: '🏠', label: 'Dashboard',       group: 'OVERVIEW' },
  { id: 'bb84',         icon: '🔑', label: 'BB84 QKD',          group: 'SIMULATIONS' },
  { id: 'qrng',         icon: '🎲', label: 'Quantum RNG',        group: 'SIMULATIONS' },
  { id: 'entanglement', icon: '🔗', label: 'Entanglement',       group: 'SIMULATIONS' },
  { id: 'grover',       icon: '🔍', label: "Grover's Search",    group: 'SIMULATIONS' },
  { id: 'lattice',      icon: '🔒', label: 'Lattice Encryption', group: 'SIMULATIONS' },
  { id: 'blockchain',   icon: '⛓️', label: 'Blockchain',         group: 'APPLICATIONS' },
  { id: 'performance',  icon: '📊', label: 'Performance',        group: 'APPLICATIONS' },
];

export default function Sidebar({ activePage, onNavigate }) {
  const groups = [...new Set(NAV_ITEMS.map(i => i.group))];

  return (
    <aside className="sidebar">
      <div className="sidebar-logo">
        <h1>⚛️ PQC<br/>Dashboard</h1>
        <p>Post-Quantum Cryptography</p>
      </div>

      <nav className="sidebar-nav">
        {groups.map(group => (
          <React.Fragment key={group}>
            <div className="nav-label">{group}</div>
            {NAV_ITEMS.filter(i => i.group === group).map(item => (
              <button
                key={item.id}
                className={`nav-item ${activePage === item.id ? 'active' : ''}`}
                onClick={() => onNavigate(item.id)}
              >
                <span className="nav-icon">{item.icon}</span>
                <span>{item.label}</span>
              </button>
            ))}
          </React.Fragment>
        ))}
      </nav>

      <div className="sidebar-footer">
        <p>v2.0 — React + Flask</p>
        <p style={{ marginTop: 4, color: '#2d3a5a' }}>Yogesh Sai J · VLSI Design</p>
      </div>
    </aside>
  );
}
