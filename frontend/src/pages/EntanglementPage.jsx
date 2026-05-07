import React, { useState } from 'react';
import axios from 'axios';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis,
  CartesianGrid, Tooltip, Cell, PieChart, Pie
} from 'recharts';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function EntanglementPage() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [shots, setShots] = useState(200);

  async function run() {
    setLoading(true);
    setError(null);
    try {
      const { data } = await axios.post(`${API}/entanglement`, { shots });
      setResult(data);
    } catch (e) {
      setError('Backend unreachable.');
    } finally {
      setLoading(false);
    }
  }

  const countsData = result ? [
    { name: '|00⟩', value: result.counts['00'], fill: '#7B2FBE' },
    { name: '|01⟩', value: result.counts['01'], fill: '#FF2D78' },
    { name: '|10⟩', value: result.counts['10'], fill: '#FF6B35' },
    { name: '|11⟩', value: result.counts['11'], fill: '#00E5FF' }
  ] : [];

  return (
    <div>
      <div className="page-header">
        <h2>🔗 Quantum Entanglement Demo</h2>
        <p>Observe the "spooky action at a distance". In an entangled Bell state,
          measuring one qubit instantly determines the state of the other, no matter the distance.</p>
      </div>

      <div className="grid-sidebar">
        {/* Controls */}
        <div className="card">
          <div className="card-header"><span className="card-title">⚙️ Bell State Config</span></div>
          <div className="card-body">
            <div className="form-group">
              <label className="form-label">Measurement Shots: {shots}</label>
              <input type="range" className="form-range" min={100} max={1000} step={100}
                value={shots} onChange={e => setShots(+e.target.value)} />
            </div>
            <button className="btn btn-primary" style={{ width: '100%', justifyContent: 'center' }}
              onClick={run} disabled={loading}>
              {loading ? <><span className="spinner" /> Measuring...</> : '⚛️ Create Bell Pair'}
            </button>

            <div className="divider" />
            <div className="alert alert-info" style={{ fontSize: '0.8rem', padding: '12px' }}>
              <strong>State Prepared:</strong><br/>
              |Φ+⟩ = (|00⟩ + |11⟩) / √2
            </div>

            <div style={{ fontSize: '0.78rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
              <strong style={{ color: 'var(--accent-violet)', display: 'block', marginBottom: 4 }}>Protocol:</strong>
              1. Qubit 0 gets Hadamard (H)<br/>
              2. Qubit 0,1 get CNOT gate<br/>
              3. Qubits are now entangled<br/>
              4. Perfect correlation: measuring 0 gives the result for 1.
            </div>
          </div>
        </div>

        {/* Results */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          {result ? (
            <>
              {/* Metrics */}
              <div className="metrics-grid">
                <MetricCard label="Correlation" value={`${result.correlation_pct}%`}
                  variant={result.correlation_pct > 95 ? 'green' : 'default'} icon="🎯" />
                <MetricCard label="CHSH Value" value={result.chsh_value}
                   variant={result.violates_chsh ? 'green' : 'default'} icon="⚖️" sub="Classical Limit: 2.0" />
                <MetricCard label="Entangled States" value={result.correlated} icon="🔗" />
                <MetricCard label="Time" value={`${result.elapsed_ms}ms`} icon="⏱️" />
              </div>

              <div className="grid-2">
                {/* Measurement Chart */}
                <div className="card">
                  <div className="card-header"><span className="card-title">📊 Measurement Outcomes</span></div>
                  <div className="card-body">
                    <ResponsiveContainer width="100%" height={220}>
                      <BarChart data={countsData}>
                        <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
                        <XAxis dataKey="name" tick={{ fill: '#8B9CC8', fontSize: 13 }} />
                        <YAxis tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                        <Tooltip
                          contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                        />
                        <Bar dataKey="value" radius={[4, 4, 0, 0]}>
                          {countsData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={entry.fill} />
                          ))}
                        </Bar>
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                </div>

                {/* History */}
                <div className="card">
                  <div className="card-header"><span className="card-title">📋 Live Shot History (First 10)</span></div>
                  <div className="card-body" style={{ padding: 0 }}>
                    <div className="table-wrapper">
                      <table>
                        <thead>
                          <tr>
                            <th>Shot</th>
                            <th>Qubit 0</th>
                            <th>Qubit 1</th>
                            <th>Match</th>
                          </tr>
                        </thead>
                        <tbody>
                          {result.shot_history.slice(0, 10).map((s, i) => (
                            <tr key={i}>
                              <td style={{ color: 'var(--text-muted)' }}>#{s.shot}</td>
                              <td>
                                <span className={`badge ${s.qubit0 === 1 ? 'badge-info' : 'badge-danger'}`} style={{ width: 30, justifyContent: 'center' }}>
                                  {s.qubit0}
                                </span>
                              </td>
                              <td>
                                <span className={`badge ${s.qubit1 === 1 ? 'badge-info' : 'badge-danger'}`} style={{ width: 30, justifyContent: 'center' }}>
                                  {s.qubit1}
                                </span>
                              </td>
                              <td style={{ textAlign: 'center' }}>
                                {s.qubit0 === s.qubit1 ? '✅' : '❌'}
                              </td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>
              </div>

              {/* Analysis expander */}
              <div className="card" style={{ background: 'rgba(0, 229, 255, 0.03)', borderColor: 'rgba(0, 229, 255, 0.1)' }}>
                <div className="card-body" style={{ display: 'flex', gap: 16, alignItems: 'center' }}>
                  <div style={{ fontSize: '2rem' }}>💡</div>
                  <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>
                    <strong style={{ color: 'var(--accent-cyan)' }}>Quantum Verification:</strong> Your CHSH value of <strong>{result.chsh_value}</strong>
                    {result.violates_chsh
                      ? " exceeds the classical limit (2.0), proving that these correlations cannot be explained by hidden variables. This is a purely quantum phenomenon."
                      : " indicates correlations that could be explained classically."
                    }
                  </div>
                </div>
              </div>
            </>
          ) : (
            <div className="card" style={{ padding: '60px 40px', textAlign: 'center' }}>
              <div style={{ fontSize: '4rem', marginBottom: 16 }}>🔗</div>
              <p style={{ color: 'var(--text-muted)' }}>Generate entangled Bell pairs to see quantum correlation</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
