import React, { useState } from 'react';
import axios from 'axios';
import {
  ResponsiveContainer, ScatterChart, Scatter, XAxis, YAxis,
  CartesianGrid, Tooltip, BarChart, Bar, Cell, Legend
} from 'recharts';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function BB84Page() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [keyLength, setKeyLength] = useState(12);
  const [eavesdrop, setEavesdrop] = useState(false);

  async function run() {
    setLoading(true); setError(null);
    try {
      const { data } = await axios.post(`${API}/bb84`, { key_length: keyLength, eavesdrop });
      setResult(data);
    } catch (e) {
      setError('Backend unreachable. Make sure Flask is running on port 5000.');
    } finally {
      setLoading(false);
    }
  }

  const basisData = result ? result.alice_bits.map((bit, i) => ({
    i, aliceBit: bit, bobResult: result.bob_results[i],
    aliceBasis: result.alice_bases[i], bobBasis: result.bob_bases[i],
    matched: result.matching_indices.includes(i)
  })) : [];

  return (
    <div>
      <div className="page-header">
        <h2>🔑 BB84 Quantum Key Distribution</h2>
        <p>Simulate the BB84 protocol — the first quantum cryptography protocol providing
          information-theoretic security via photon polarization.</p>
      </div>

      <div className="grid-sidebar">
        {/* Controls */}
        <div className="card">
          <div className="card-header"><span className="card-title">⚙️ Parameters</span></div>
          <div className="card-body">
            <div className="form-group">
              <label className="form-label">Key Length: {keyLength} qubits</label>
              <input type="range" className="form-range" min={4} max={32} step={2}
                value={keyLength} onChange={e => setKeyLength(+e.target.value)} />
            </div>
            <div className="form-group">
              <label className="toggle-label">
                <input type="checkbox" className="toggle-input" checked={eavesdrop}
                  onChange={e => setEavesdrop(e.target.checked)} />
                <div className="toggle-track" />
                Simulate Eavesdropper (Eve)
              </label>
            </div>
            <button className="btn btn-primary" style={{ width: '100%', justifyContent: 'center', marginTop: 8 }}
              onClick={run} disabled={loading}>
              {loading ? <><span className="spinner" /> Running...</> : '⚛️ Run BB84 Protocol'}
            </button>
            {error && <div className="alert alert-danger" style={{ marginTop: 12 }}>{error}</div>}

            <div className="divider" />
            <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', lineHeight: 1.8 }}>
              <strong style={{ color: 'var(--accent-cyan)', display: 'block', marginBottom: 6 }}>How BB84 works:</strong>
              1. Alice sends photons in random bases<br />
              2. Bob measures in random bases<br />
              3. They compare bases publicly<br />
              4. Matching bases → shared key bits<br />
              5. QBER &gt;11% → eavesdropper detected
            </div>
          </div>
        </div>

        {/* Results */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          {result ? (
            <>
              {/* Status */}
              <div className={`alert ${result.security_status === 'SECURE' ? 'alert-success' : 'alert-danger'}`}>
                {result.security_status === 'SECURE'
                  ? '✓ Channel Secure — No eavesdropper detected'
                  : '⚠ Channel Compromised — Eve detected! QBER too high'}
              </div>

              {/* Metrics */}
              <div className="metrics-grid">
                <MetricCard label="Qubits Sent" value={result.key_length} icon="📤" />
                <MetricCard label="Matching Bases" value={result.matching_indices.length} icon="✓" variant="green" />
                <MetricCard label="Shared Key Bits" value={result.shared_key.length} icon="🔑" />
                <MetricCard label="Efficiency" value={`${result.efficiency}%`} icon="⚡" />
                <MetricCard label="QBER" value={`${result.qber}%`} icon="📊"
                  variant={result.qber > 11 ? 'danger' : 'green'} />
                <MetricCard label="Time" value={`${result.elapsed_ms}ms`} icon="⏱️" />
              </div>

              {/* Transmission chart */}
              <div className="card">
                <div className="card-header"><span className="card-title">📊 Qubit Transmission</span></div>
                <div className="card-body">
                  <ResponsiveContainer width="100%" height={220}>
                    <BarChart data={basisData} margin={{ top: 5, right: 10, left: -20, bottom: 5 }}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                      <XAxis dataKey="i" tick={{ fill: '#8B9CC8', fontSize: 11 }} label={{ value: 'Qubit Position', position: 'insideBottom', fill: '#8B9CC8', offset: -2 }} />
                      <YAxis tick={{ fill: '#8B9CC8', fontSize: 11 }} domain={[0, 1]} />
                      <Tooltip
                        contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                        labelStyle={{ color: '#00E5FF' }}
                        formatter={(v, n) => [v, n === 'aliceBit' ? "Alice's Bit" : "Bob's Result"]}
                      />
                      <Legend wrapperStyle={{ color: '#8B9CC8', fontSize: 12 }} />
                      <Bar dataKey="aliceBit" name="Alice's Bit" fill="#7B2FBE" radius={[3,3,0,0]}>
                        {basisData.map((d, i) => (
                          <Cell key={i} fill={d.matched ? '#7B2FBE' : 'rgba(123,47,190,0.4)'} />
                        ))}
                      </Bar>
                      <Bar dataKey="bobResult" name="Bob's Result" fill="#00E5FF" radius={[3,3,0,0]}>
                        {basisData.map((d, i) => (
                          <Cell key={i} fill={d.matched ? '#00E5FF' : 'rgba(0,229,255,0.3)'} />
                        ))}
                      </Bar>
                    </BarChart>
                  </ResponsiveContainer>
                  <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textAlign: 'center', marginTop: 8 }}>
                    Bright = matching basis (contributes to shared key)
                  </p>
                </div>
              </div>

              {/* Shared key display */}
              <div className="card">
                <div className="card-header"><span className="card-title">🔑 Shared Secret Key</span></div>
                <div className="card-body">
                  <div className="code-block">[{result.shared_key.join(', ')}]</div>
                  <div style={{ marginTop: 12, display: 'flex', gap: 8, flexWrap: 'wrap' }}>
                    {result.alice_bases.map((b, i) => (
                      <span key={i} style={{
                        padding: '3px 8px',
                        borderRadius: 4,
                        fontSize: '0.7rem',
                        fontFamily: 'var(--font-mono)',
                        background: result.matching_indices.includes(i) ? 'rgba(0,255,136,0.15)' : 'rgba(255,255,255,0.04)',
                        color: result.matching_indices.includes(i) ? 'var(--accent-green)' : 'var(--text-muted)',
                        border: `1px solid ${result.matching_indices.includes(i) ? 'rgba(0,255,136,0.3)' : 'transparent'}`
                      }}>
                        {i}: {b}/{result.bob_bases[i]}
                      </span>
                    ))}
                  </div>
                  <p style={{ fontSize: '0.72rem', color: 'var(--text-muted)', marginTop: 8 }}>
                    Green = matching basis pairs that form the key
                  </p>
                </div>
              </div>
            </>
          ) : (
            <div className="card" style={{ padding: '60px 40px', textAlign: 'center' }}>
              <div style={{ fontSize: '4rem', marginBottom: 16 }}>🔑</div>
              <p style={{ color: 'var(--text-muted)' }}>Configure parameters and click Run BB84 Protocol</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
