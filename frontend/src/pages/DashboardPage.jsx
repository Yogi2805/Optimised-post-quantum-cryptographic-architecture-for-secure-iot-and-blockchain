import React from 'react';

export default function DashboardPage({ onNavigate }) {
  const cards = [
    { id: 'bb84',         icon: '🔑', title: 'BB84 QKD',           desc: 'Quantum key distribution via photon polarization. Secure against any eavesdropper.' },
    { id: 'qrng',         icon: '🎲', title: 'Quantum RNG',         desc: 'True randomness via Hadamard superposition collapse — cryptographically verified.' },
    { id: 'entanglement', icon: '🔗', title: 'Entanglement',        desc: 'Bell pair demonstration: Einstein\'s "spooky action at a distance" in action.' },
    { id: 'grover',       icon: '🔍', title: "Grover's Search",     desc: 'Quantum search speedup O(√N). Demonstrates quantum advantage over classical.' },
    { id: 'lattice',      icon: '🔒', title: 'Lattice Encryption',  desc: 'Ring-LWE encryption. NIST-standard PQC resistant to Shor\'s algorithm.' },
    { id: 'blockchain',   icon: '⛓️', title: 'Quantum Blockchain',  desc: 'SHA3-256 + Dilithium-like signatures. Future-proof distributed ledger.' },
    { id: 'performance',  icon: '📊', title: 'Performance',         desc: 'Classical vs Post-Quantum benchmark comparison and NIST standards.' },
  ];

  const stats = [
    { label: 'Simulations', value: '7', icon: '⚛️' },
    { label: 'NIST Standards', value: '4', icon: '📋' },
    { label: 'Security Level', value: '128-bit', icon: '🛡️' },
    { label: 'Backend', value: 'Flask', icon: '🐍' },
  ];

  return (
    <div>
      {/* Hero */}
      <div style={{
        background: 'linear-gradient(135deg, rgba(123,47,190,0.2) 0%, rgba(0,229,255,0.1) 100%)',
        border: '1px solid rgba(123,47,190,0.3)',
        borderRadius: 'var(--radius-xl)',
        padding: '40px 48px',
        marginBottom: 32,
        position: 'relative',
        overflow: 'hidden'
      }}>
        <div style={{
          position: 'absolute', top: -40, right: -40,
          width: 200, height: 200,
          background: 'radial-gradient(circle, rgba(0,229,255,0.15) 0%, transparent 70%)',
          borderRadius: '50%'
        }} />
        <div style={{
          position: 'absolute', bottom: -60, left: 200,
          width: 300, height: 300,
          background: 'radial-gradient(circle, rgba(123,47,190,0.1) 0%, transparent 70%)',
          borderRadius: '50%'
        }} />
        <div style={{ position: 'relative', zIndex: 1 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginBottom: 16 }}>
            <span style={{ fontSize: '3rem' }}>⚛️</span>
            <div>
              <h1 style={{
                fontSize: '2.2rem', fontWeight: 800,
                background: 'linear-gradient(135deg, #7B2FBE 0%, #00E5FF 100%)',
                WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent',
                backgroundClip: 'text', lineHeight: 1.2
              }}>
                Post-Quantum Cryptographic<br/>Architecture
              </h1>
            </div>
          </div>
          <p style={{ color: 'var(--text-secondary)', maxWidth: 640, fontSize: '0.95rem', lineHeight: 1.7 }}>
            An optimised architecture for secure IoT and Blockchain applications using Ring-LWE,
            quantum-safe signatures, and NTT-optimised polynomial arithmetic. Built by
            <span style={{ color: 'var(--accent-cyan)' }}> Yogesh Sai J</span>,
            VLSI Design — Rajlakshmi Institute of Technology.
          </p>
          <div style={{ display: 'flex', gap: 12, marginTop: 20 }}>
            <span className="badge badge-success">✓ Quantum-Safe</span>
            <span className="badge badge-info">⚛️ NIST PQC 2024</span>
            <span className="badge badge-warning">🔬 Research Demo</span>
          </div>
        </div>
      </div>

      {/* Quick Stats */}
      <div className="metrics-grid" style={{ marginBottom: 32 }}>
        {stats.map(s => (
          <div key={s.label} className="metric-card">
            <div className="metric-label">{s.icon} {s.label}</div>
            <div className="metric-value gradient">{s.value}</div>
          </div>
        ))}
      </div>

      {/* Module Cards */}
      <h3 style={{ fontSize: '1rem', fontWeight: 600, color: 'var(--text-secondary)', marginBottom: 16,
        textTransform: 'uppercase', letterSpacing: '0.08em' }}>Simulation Modules</h3>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: 16 }}>
        {cards.map(card => (
          <button
            key={card.id}
            onClick={() => onNavigate(card.id)}
            style={{
              background: 'var(--bg-card)',
              border: '1px solid var(--border-subtle)',
              borderRadius: 'var(--radius-lg)',
              padding: '24px',
              textAlign: 'left',
              cursor: 'pointer',
              transition: 'var(--transition)',
              position: 'relative',
              overflow: 'hidden',
              fontFamily: 'var(--font-main)',
            }}
            onMouseEnter={e => {
              e.currentTarget.style.borderColor = 'rgba(123,47,190,0.4)';
              e.currentTarget.style.transform = 'translateY(-3px)';
              e.currentTarget.style.boxShadow = '0 8px 32px rgba(123,47,190,0.25)';
            }}
            onMouseLeave={e => {
              e.currentTarget.style.borderColor = 'var(--border-subtle)';
              e.currentTarget.style.transform = 'translateY(0)';
              e.currentTarget.style.boxShadow = 'none';
            }}
          >
            <div style={{ fontSize: '2rem', marginBottom: 12 }}>{card.icon}</div>
            <div style={{ fontWeight: 700, fontSize: '1rem', color: 'var(--text-primary)', marginBottom: 6 }}>
              {card.title}
            </div>
            <div style={{ fontSize: '0.82rem', color: 'var(--text-secondary)', lineHeight: 1.5 }}>
              {card.desc}
            </div>
            <div style={{
              position: 'absolute', bottom: 16, right: 16,
              color: 'var(--accent-violet)', fontSize: '1.2rem'
            }}>→</div>
          </button>
        ))}
      </div>
    </div>
  );
}
