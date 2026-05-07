import React, { useState } from 'react';
import axios from 'axios';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis,
  CartesianGrid, Tooltip, Cell, ReferenceLine
} from 'recharts';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function GroverPage() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [target, setTarget] = useState('11');
  const [shots, setShots] = useState(1000);

  async function search() {
    setLoading(true); setError(null);
    try {
      const { data } = await axios.post(`${API}/grover`, { target, shots });
      setResult(data);
    } catch (e) {
      setError('Backend unreachable.');
    } finally {
      setLoading(false);
    }
  }

  const chartData = result ? Object.keys(result.counts).sort().map(k => ({
    name: `|${k}⟩`,
    value: result.counts[k],
    prob: result.probabilities[k],
    isTarget: k === target
  })) : [];

  return (
    <div>
      <div className="page-header">
        <h2>🔍 Grover's Search Algorithm</h2>
        <p>A quantum algorithm for searching an unstructured database with O(√N) speedup.
          While a classical computer takes N steps, a quantum computer finds it in significantly fewer iterations.</p>
      </div>

      <div className="grid-sidebar">
        {/* Controls */}
        <div className="card">
          <div className="card-header"><span className="card-title">⚙️ Search Parameters</span></div>
          <div className="card-body">
            <div className="form-group">
              <label className="form-label">Target State (Marked Item)</label>
              <select className="form-select" value={target} onChange={e => setTarget(e.target.value)}>
                <option value="00">|00⟩</option>
                <option value="01">|01⟩</option>
                <option value="10">|10⟩</option>
                <option value="11">|11⟩</option>
              </select>
            </div>
            <div className="form-group">
              <label className="form-label">Measurement Shots: {shots}</label>
              <input type="range" className="form-range" min={100} max={2000} step={100}
                value={shots} onChange={e => setShots(+e.target.value)} />
            </div>
            <button className="btn btn-primary" style={{ width: '100%', justifyContent: 'center' }}
              onClick={search} disabled={loading}>
              {loading ? <><span className="spinner" /> Searching...</> : '⚛️ Run Grover Search'}
            </button>

            <div className="divider" />
            <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
              <strong style={{ color: 'var(--accent-orange)', display: 'block', marginBottom: 4 }}>The Mechanism:</strong>
              1. <strong>Superposition:</strong> Start with all states equally likely.<br/>
              2. <strong>Oracle:</strong> "Mark" the target by flipping its amplitude phase.<br/>
              3. <strong>Diffusion:</strong> Reflect amplitudes around the average, amplifying the marked state.<br/>
              4. <strong>Measurement:</strong> High probability of finding target.
            </div>
          </div>
        </div>

        {/* Results */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          {result ? (
            <>
              {/* Metrics */}
              <div className="metrics-grid">
                <MetricCard label="Success Rate" value={`${result.success_rate}%`}
                   variant={result.success_rate > 90 ? 'green' : 'default'} icon="🎯" />
                <MetricCard label="Speedup" value={result.quantum_speedup} icon="⚡" sub="Quantum Advantage" />
                <MetricCard label="Iterations" value={result.n_iterations} icon="🔄" sub="Optimal steps" />
                <MetricCard label="States" value={result.n_states} icon="📊" />
              </div>

              {/* Chart */}
              <div className="card">
                <div className="card-header">
                  <span className="card-title">📊 Search Result Distribution</span>
                  <span className="badge badge-info">Classical Expected: {result.classical_expected}</span>
                </div>
                <div className="card-body">
                  <ResponsiveContainer width="100%" height={260}>
                    <BarChart data={chartData} margin={{ top: 20, right: 30, left: 0, bottom: 0 }}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
                      <XAxis dataKey="name" tick={{ fill: '#8B9CC8', fontSize: 14 }} />
                      <YAxis tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                      <Tooltip
                        contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                      />
                      <ReferenceLine y={result.classical_expected} stroke="#FF2D78" strokeDasharray="5 5"
                         label={{ value: 'Classical limit', fill: '#FF2D78', fontSize: 11, position: 'insideTopRight' }} />
                      <Bar dataKey="value" radius={[6, 6, 0, 0]} barSize={60}>
                        {chartData.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={entry.isTarget ? '#00E5FF' : 'rgba(123, 47, 190, 0.4)'} />
                        ))}
                      </Bar>
                    </BarChart>
                  </ResponsiveContainer>
                  <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textAlign: 'center', marginTop: 12 }}>
                    The target state <strong style={{ color: 'var(--accent-cyan)' }}>|{result.target}⟩</strong> is amplified while other states are suppressed.
                  </p>
                </div>
              </div>

              {/* Probability View */}
              <div className="grid-2">
                <div className="card">
                  <div className="card-header"><span className="card-title">📈 Final Amplitudes</span></div>
                  <div className="card-body">
                    <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                      {chartData.map(d => (
                        <div key={d.name} style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                          <span style={{ width: 40, fontFamily: 'var(--font-mono)', fontSize: '0.85rem' }}>{d.name}</span>
                          <div className="progress-bar-container" style={{ flex: 1 }}>
                            <div className="progress-bar-fill" style={{
                              width: `${d.prob * 100}%`,
                              background: d.isTarget ? 'var(--gradient-main)' : 'rgba(255,255,255,0.1)'
                            }} />
                          </div>
                          <span style={{ width: 45, fontSize: '0.75rem', color: d.isTarget ? 'var(--accent-cyan)' : 'var(--text-muted)' }}>
                            {(d.prob * 100).toFixed(1)}%
                          </span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>

                <div className="card">
                  <div className="card-header"><span className="card-title">📜 Logic steps</span></div>
                  <div className="card-body">
                    <ul style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: 8 }}>
                      {result.circuit_steps.map((step, i) => (
                        <li key={i} style={{ display: 'flex', gap: 12, alignItems: 'flex-start' }}>
                          <span className="badge badge-info" style={{ borderRadius: '50%', width: 22, height: 22, padding: 0, justifyContent: 'center' }}>
                            {step.step}
                          </span>
                          <div style={{ fontSize: '0.8rem' }}>
                            <div style={{ fontWeight: 600 }}>{step.gates.join(' + ')}</div>
                            <div style={{ color: 'var(--text-muted)', fontSize: '0.75rem' }}>{step.description}</div>
                          </div>
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              </div>
            </>
          ) : (
            <div className="card" style={{ padding: '60px 40px', textAlign: 'center' }}>
              <div style={{ fontSize: '4rem', marginBottom: 16 }}>🔍</div>
              <p style={{ color: 'var(--text-muted)' }}>Pick a target state to demonstrate quantum search amplification</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
